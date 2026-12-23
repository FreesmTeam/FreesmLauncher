// SPDX-License-Identifier: GPL-3.0-only
#include "CachedFileSink.h"

#include <QFile>
#include <QFileInfo>
#include <expected>
#include <utility>

#include "FileSystem.h"

namespace Net {
CachedFileSink::CachedFileSink(HttpMetaCache& cache, MetaEntryPtr entry, QString targetPath, Checksum checksum, bool eternal)
    : MetaCacheSink(entry, new ChecksumValidator(QCryptographicHash::Md5), eternal, &cache)
    , m_entry(std::move(entry))
    , m_targetPath(std::move(targetPath))
    , m_checksum(std::move(checksum))
{
    addValidator(new ChecksumValidator(m_checksum.algorithm, m_checksum.value));
}

bool CachedFileSink::validFile(const QString& path) const
{
    QFile file(path);
    QCryptographicHash hash(m_checksum.algorithm);
    return QFileInfo(path).isFile() && file.open(QIODevice::ReadOnly) && hash.addData(&file) && hash.result() == m_checksum.value;
}

void CachedFileSink::invalidate()
{
    m_entry->setStale(true);
    m_entry->setETag({});
    m_entry->setRemoteChangedTimestamp({});
}

auto CachedFileSink::copyToTarget() -> Result<CopyResult>
{
    QFile input(m_filename);
    if (!input.open(QIODevice::ReadOnly)) {
        return CopyResult::InvalidCache;
    }

    QCryptographicHash hash(m_checksum.algorithm);
    if (!hash.addData(&input) || hash.result() != m_checksum.value) {
        return CopyResult::InvalidCache;
    }

    if (!FS::ensureFilePathExists(m_targetPath)) {
        return std::unexpected(QObject::tr("Could not create the parent directory for %1.").arg(m_targetPath));
    }

    if (!input.copy(m_targetPath)) {
        return std::unexpected(QObject::tr("Could not write %1: %2").arg(m_targetPath, input.errorString()));
    }

    return CopyResult::Succeeded;
}

auto CachedFileSink::initCache(QNetworkRequest& request) -> InitResult
{
    if (m_checksum.value.isEmpty() || m_checksum.value.size() != QCryptographicHash::hashLength(m_checksum.algorithm)) {
        return std::unexpected(QObject::tr("Invalid expected checksum for %1.").arg(m_targetPath));
    }
    if (!m_entry->isStale()) {
        TRY_INTO(const auto copied, copyToTarget())
        if (copied == CopyResult::Succeeded) {
            return InitType::CacheHit;
        }
        invalidate();
    } else if ((!m_entry->getETag().isEmpty() || !m_entry->getRemoteChangedTimestamp().isEmpty()) && !validFile(m_filename)) {
        // A 304 must never preserve a corrupt file just because its HTTP metadata is still present.
        invalidate();
    }
    return MetaCacheSink::initCache(request);
}

auto CachedFileSink::finalizeCache(QNetworkReply& reply) -> Result<>
{
    TRY(MetaCacheSink::finalizeCache(reply))
    TRY_INTO(const auto copied, copyToTarget())
    if (copied == CopyResult::InvalidCache) {
        invalidate();
        return std::unexpected(QObject::tr("Cached file failed checksum validation for %1.").arg(m_targetPath));
    }
    return {};
}

bool CachedFileSink::hasLocalData()
{
    // AcceptLocalFiles may only bypass a network failure if the actual target is ready.
    return validFile(m_targetPath);
}
}  // namespace Net

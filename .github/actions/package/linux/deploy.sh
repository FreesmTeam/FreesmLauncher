#!/bin/sh
# Deploy an AppDir with quick-sharun inside the Arch image.
set -eu

appdir=$1
qt_plugins=$2
shift 2

for p in "$qt_plugins"/*/*.so; do
    if ldd "$p" 2>/dev/null | grep -q "not found"; then
        echo "Skipping $p (missing dependencies)"
        rm -f "$p"
    fi
done

exec quick-sharun "$appdir"/bin/* "$qt_plugins"/*/*.so "$@"

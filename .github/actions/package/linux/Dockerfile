FROM ghcr.io/pkgforge-dev/archlinux:latest

# quick-sharun must run on Arch so that the debloated Mesa from
# archlinux-pkgs-debloated (built against Arch's glibc) is deployed.
RUN pacman -Syu --noconfirm --needed \
      base-devel wget patchelf strace xorg-server-xvfb dbus libtiff \
      fontconfig gamemode libxkbcommon libxkbcommon-x11 \
      xcb-util-cursor xcb-util-image xcb-util-renderutil xcb-util-wm && \
    wget -qO /usr/local/bin/quick-sharun \
      https://raw.githubusercontent.com/pkgforge-dev/Anylinux-AppImages/main/useful-tools/quick-sharun.sh && \
    chmod +x /usr/local/bin/quick-sharun && \
    wget -qO /tmp/get-debloated-pkgs.sh \
      https://raw.githubusercontent.com/pkgforge-dev/Anylinux-AppImages/main/useful-tools/get-debloated-pkgs.sh && \
    chmod +x /tmp/get-debloated-pkgs.sh && \
    /tmp/get-debloated-pkgs.sh --add-mesa --prefer-nano && \
    rm /tmp/get-debloated-pkgs.sh

COPY deploy.sh /usr/local/bin/deploy
RUN chmod +x /usr/local/bin/deploy

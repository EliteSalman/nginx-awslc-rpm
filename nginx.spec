%global debug_package %{nil}
%global awslc_version 5.15.0
%global acme_version 0.4.2
%global ngx_brotli_commit a71f9312c2deb28875acc7bacfdd5695a111aa53
%global brotli_commit ed738e842d2fbdf2d6459e39267a633c4a9b2f5d
%global headers_more_version 0.39
%global zstd_version 0.1.1
%global geoip2_version 3.4
%global cache_purge_version 2.5.3

Name:           nginx
Version:        1.31.10
Release:        2%{?dist}
Summary:        High-performance HTTP server and reverse proxy built with AWS-LC
License:        BSD-2-Clause AND Apache-2.0 AND ISC AND MIT
URL:            https://nginx.org
Packager:       Salman Shafi <hello@salmanshafi.net>

Source0:        https://nginx.org/download/nginx-%{version}.tar.gz
Source1:        https://github.com/aws/aws-lc/archive/refs/tags/v%{awslc_version}.tar.gz
Source2:        https://github.com/nginx/nginx-acme/archive/refs/tags/v%{acme_version}.tar.gz
Source3:        https://github.com/google/ngx_brotli/archive/%{ngx_brotli_commit}.tar.gz
Source8:        https://github.com/google/brotli/archive/%{brotli_commit}.tar.gz
Source4:        https://github.com/openresty/headers-more-nginx-module/archive/refs/tags/v%{headers_more_version}.tar.gz
Source5:        https://github.com/tokers/zstd-nginx-module/archive/refs/tags/%{zstd_version}.tar.gz
Source6:        https://github.com/leev/ngx_http_geoip2_module/archive/refs/tags/%{geoip2_version}.tar.gz
Source7:        https://github.com/nginx-modules/ngx_cache_purge/archive/refs/tags/%{cache_purge_version}.tar.gz

Source10:       https://raw.githubusercontent.com/nginx/pkg-oss/master/rpm/SOURCES/nginx.conf
Source11:       https://raw.githubusercontent.com/nginx/pkg-oss/master/rpm/SOURCES/nginx.default.conf
Source20:       https://raw.githubusercontent.com/nginx/pkg-oss/master/rpm/SOURCES/nginx.service
Source30:       https://raw.githubusercontent.com/nginx/pkg-oss/master/rpm/SOURCES/logrotate

BuildRequires:  cargo
BuildRequires:  clang-devel
BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  gd-devel
BuildRequires:  libmaxminddb-devel
BuildRequires:  libxml2-devel
BuildRequires:  libxslt-devel
BuildRequires:  libzstd-devel
BuildRequires:  make
BuildRequires:  ninja-build
BuildRequires:  pcre2-devel
BuildRequires:  perl-interpreter
BuildRequires:  rust
BuildRequires:  systemd-rpm-macros
BuildRequires:  zlib-devel

Requires:       logrotate
%{?systemd_requires}
%{?sysusers_requires}

Provides:       webserver

%description
NGINX Mainline web server and reverse proxy compiled with Fedora/Red Hat
filesystem paths, hardening flags, Control API, JSON module, dynamic
module support, and static linkage against AWS-LC for TLS 1.3 and HTTP/3.

%package all-modules
Summary:        Meta-package installing all dynamic NGINX modules
Requires:       %{name}-mod-http-acme = %{version}-%{release}
Requires:       %{name}-mod-http-brotli = %{version}-%{release}
Requires:       %{name}-mod-http-cache-purge = %{version}-%{release}
Requires:       %{name}-mod-http-geoip2 = %{version}-%{release}
Requires:       %{name}-mod-http-headers-more = %{version}-%{release}
Requires:       %{name}-mod-http-image-filter = %{version}-%{release}
Requires:       %{name}-mod-http-xslt-filter = %{version}-%{release}
Requires:       %{name}-mod-http-zstd = %{version}-%{release}
Requires:       %{name}-mod-stream = %{version}-%{release}
Requires:       %{name}-mod-stream-geoip2 = %{version}-%{release}

%description all-modules
Meta-package that installs all available dynamic NGINX modules.

%package mod-http-acme
Summary:        NGINX native ACME protocol module
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description mod-http-acme
Official NGINX dynamic module for automated ACMEv2 (RFC 8555) TLS
certificate issuance and renewal.

%package mod-http-brotli
Summary:        NGINX Brotli compression modules
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description mod-http-brotli
Dynamic Brotli filter and static pre-compressed asset modules for NGINX.

%package mod-http-cache-purge
Summary:        NGINX cache purge module
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description mod-http-cache-purge
Dynamic NGINX module enabling selective purging of FastCGI, proxy,
SCGI, and uWSGI cached responses.

%package mod-http-geoip2
Summary:        NGINX HTTP GeoIP2 module
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description mod-http-geoip2
Dynamic HTTP module for MaxMind GeoIP2 (.mmdb) database lookups in NGINX.

%package mod-http-headers-more
Summary:        NGINX headers-more filter module
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description mod-http-headers-more
Dynamic NGINX module for setting, replacing, and clearing arbitrary
input and output HTTP headers.

%package mod-http-image-filter
Summary:        NGINX HTTP image filter module
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description mod-http-image-filter
Dynamic HTTP image filter module for NGINX using libgd.

%package mod-http-xslt-filter
Summary:        NGINX XSLT module
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description mod-http-xslt-filter
Dynamic XSLT transformation module for NGINX.

%package mod-http-zstd
Summary:        NGINX Zstandard compression modules
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description mod-http-zstd
Dynamic Zstandard (zstd) response filter and static pre-compressed
asset modules for NGINX.

%package mod-stream
Summary:        NGINX stream proxy modules
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description mod-stream
Dynamic TCP and UDP stream proxy modules for NGINX.

%package mod-stream-geoip2
Summary:        NGINX stream GeoIP2 module
Requires:       %{name}-mod-stream%{?_isa} = %{version}-%{release}

%description mod-stream-geoip2
Dynamic Stream module for MaxMind GeoIP2 (.mmdb) database lookups in NGINX.

%prep
%setup -q -a 1 -a 2 -a 3 -a 4 -a 5 -a 6 -a 7 -a 8

# ngx_brotli declares Brotli as a Git submodule. GitHub source archives
# omit submodules, so restore the exact pinned submodule layout locally.
mv brotli-%{brotli_commit} \
    ngx_brotli-%{ngx_brotli_commit}/deps/brotli

cp -p %{S:10} nginx.conf
sed -i '/^pid /a include /usr/share/nginx/modules/*.conf;' nginx.conf

cat > nginx.sysusers.conf << 'EOF'
u nginx - "Nginx web server" /var/lib/nginx /sbin/nologin
EOF

%build
AWSLC_DIR="%{_builddir}/%{name}-%{version}/aws-lc-%{awslc_version}"
AWSLC_PREFIX="%{_builddir}/%{name}-%{version}/awslc-prefix"

cmake -S "${AWSLC_DIR}" -B "${AWSLC_DIR}/build" -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX="${AWSLC_PREFIX}" \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DCMAKE_POSITION_INDEPENDENT_CODE=ON \
    -DCMAKE_C_FLAGS="%{optflags} -fno-lto" \
    -DCMAKE_CXX_FLAGS="%{optflags} -fno-lto" \
    -DBUILD_SHARED_LIBS=OFF \
    -DBUILD_TESTING=OFF \
    -DBUILD_TOOL=OFF \
    -DDISABLE_GO=ON

cmake --build "${AWSLC_DIR}/build" %{?_smp_mflags}
cmake --install "${AWSLC_DIR}/build"

export CARGO_HOME="%{_builddir}/.cargo"
export OPENSSL_STATIC=1
export OPENSSL_INCLUDE_DIR="${AWSLC_PREFIX}/include"
export OPENSSL_LIB_DIR="${AWSLC_PREFIX}/lib"

./configure \
    --prefix=%{_datadir}/nginx \
    --sbin-path=%{_sbindir}/nginx \
    --modules-path=%{_libdir}/nginx/modules \
    --conf-path=%{_sysconfdir}/nginx/nginx.conf \
    --error-log-path=%{_localstatedir}/log/nginx/error.log \
    --http-log-path=%{_localstatedir}/log/nginx/access.log \
    --http-client-body-temp-path=%{_localstatedir}/lib/nginx/tmp/client_body \
    --http-proxy-temp-path=%{_localstatedir}/lib/nginx/tmp/proxy \
    --http-fastcgi-temp-path=%{_localstatedir}/lib/nginx/tmp/fastcgi \
    --http-uwsgi-temp-path=%{_localstatedir}/lib/nginx/tmp/uwsgi \
    --http-scgi-temp-path=%{_localstatedir}/lib/nginx/tmp/scgi \
    --pid-path=/run/nginx.pid \
    --lock-path=/run/lock/subsys/nginx \
    --user=nginx \
    --group=nginx \
    --with-control-api \
    --with-debug \
    --with-file-aio \
    --with-http_addition_module \
    --with-http_auth_request_module \
    --with-http_dav_module \
    --with-http_degradation_module \
    --with-http_flv_module \
    --with-http_gunzip_module \
    --with-http_gzip_static_module \
    --with-http_image_filter_module=dynamic \
    --with-http_json_module \
    --with-http_mp4_module \
    --with-http_random_index_module \
    --with-http_realip_module \
    --with-http_secure_link_module \
    --with-http_slice_module \
    --with-http_ssl_module \
    --with-http_stub_status_module \
    --with-http_sub_module \
    --with-http_v2_module \
    --with-http_v3_module \
    --with-http_xslt_module=dynamic \
    --with-pcre-jit \
    --with-stream=dynamic \
    --with-stream_realip_module \
    --with-stream_ssl_module \
    --with-stream_ssl_preread_module \
    --with-threads \
    --add-dynamic-module=nginx-acme-%{acme_version} \
    --add-dynamic-module=ngx_brotli-%{ngx_brotli_commit} \
    --add-dynamic-module=headers-more-nginx-module-%{headers_more_version} \
    --add-dynamic-module=zstd-nginx-module-%{zstd_version} \
    --add-dynamic-module=ngx_http_geoip2_module-%{geoip2_version} \
    --add-dynamic-module=ngx_cache_purge-%{cache_purge_version} \
    --with-cc-opt="%{optflags} -fno-lto -fPIC $(pcre2-config --cflags) -I${AWSLC_PREFIX}/include" \
    --with-ld-opt="%{__global_ldflags} -pie -L${AWSLC_PREFIX}/lib -lstdc++ -Wl,-E"

%make_build

%install
%make_install

install -D -p -m 0644 %{buildroot}%{_datadir}/nginx/man/man8/nginx.8 %{buildroot}%{_mandir}/man8/nginx.8
rm -rf %{buildroot}%{_datadir}/nginx/man
rm -rf %{buildroot}/run %{buildroot}%{_localstatedir}/run

install -d -m 0755 %{buildroot}%{_sysconfdir}/nginx/conf.d
install -d -m 0755 %{buildroot}%{_sysconfdir}/nginx/default.d
install -d -m 0755 %{buildroot}%{_datadir}/nginx/modules
install -d -m 0750 %{buildroot}%{_localstatedir}/log/nginx
install -d -m 0750 %{buildroot}%{_localstatedir}/lib/nginx
install -d -m 0750 %{buildroot}%{_localstatedir}/lib/nginx/acme
install -d -m 0750 %{buildroot}%{_localstatedir}/lib/nginx/tmp
install -d -m 0750 %{buildroot}%{_localstatedir}/lib/nginx/tmp/client_body
install -d -m 0750 %{buildroot}%{_localstatedir}/lib/nginx/tmp/proxy
install -d -m 0750 %{buildroot}%{_localstatedir}/lib/nginx/tmp/fastcgi
install -d -m 0750 %{buildroot}%{_localstatedir}/lib/nginx/tmp/uwsgi
install -d -m 0750 %{buildroot}%{_localstatedir}/lib/nginx/tmp/scgi

ln -s %{_libdir}/nginx/modules %{buildroot}%{_sysconfdir}/nginx/modules

install -D -p -m 0644 nginx.conf %{buildroot}%{_sysconfdir}/nginx/nginx.conf
install -D -p -m 0644 %{S:11} %{buildroot}%{_sysconfdir}/nginx/conf.d/default.conf
install -D -p -m 0644 %{S:20} %{buildroot}%{_unitdir}/nginx.service
install -D -p -m 0644 %{S:30} %{buildroot}%{_sysconfdir}/logrotate.d/nginx
install -D -p -m 0644 nginx.sysusers.conf %{buildroot}%{_sysusersdir}/nginx.conf

echo 'load_module "%{_libdir}/nginx/modules/ngx_http_acme_module.so";' \
    > %{buildroot}%{_datadir}/nginx/modules/50-mod-http-acme.conf

cat > %{buildroot}%{_datadir}/nginx/modules/50-mod-http-brotli.conf << 'EOF'
load_module "%{_libdir}/nginx/modules/ngx_http_brotli_filter_module.so";
load_module "%{_libdir}/nginx/modules/ngx_http_brotli_static_module.so";
EOF

echo 'load_module "%{_libdir}/nginx/modules/ngx_http_cache_purge_module.so";' \
    > %{buildroot}%{_datadir}/nginx/modules/50-mod-http-cache-purge.conf
echo 'load_module "%{_libdir}/nginx/modules/ngx_http_geoip2_module.so";' \
    > %{buildroot}%{_datadir}/nginx/modules/50-mod-http-geoip2.conf
echo 'load_module "%{_libdir}/nginx/modules/ngx_http_headers_more_filter_module.so";' \
    > %{buildroot}%{_datadir}/nginx/modules/50-mod-http-headers-more.conf
echo 'load_module "%{_libdir}/nginx/modules/ngx_http_image_filter_module.so";' \
    > %{buildroot}%{_datadir}/nginx/modules/50-mod-http-image-filter.conf
echo 'load_module "%{_libdir}/nginx/modules/ngx_http_xslt_filter_module.so";' \
    > %{buildroot}%{_datadir}/nginx/modules/50-mod-http-xslt-filter.conf

cat > %{buildroot}%{_datadir}/nginx/modules/50-mod-http-zstd.conf << 'EOF'
load_module "%{_libdir}/nginx/modules/ngx_http_zstd_filter_module.so";
load_module "%{_libdir}/nginx/modules/ngx_http_zstd_static_module.so";
EOF

echo 'load_module "%{_libdir}/nginx/modules/ngx_stream_module.so";' \
    > %{buildroot}%{_datadir}/nginx/modules/50-mod-stream.conf
echo 'load_module "%{_libdir}/nginx/modules/ngx_stream_geoip2_module.so";' \
    > %{buildroot}%{_datadir}/nginx/modules/60-mod-stream-geoip2.conf

%pre
%sysusers_create_compat %{_sysusersdir}/nginx.conf 2>/dev/null
getent group nginx >/dev/null || groupadd -r nginx
getent passwd nginx >/dev/null || \
    useradd -r -g nginx -d /var/lib/nginx -s /sbin/nologin \
            -c "Nginx web server" nginx
exit 0

%post
%systemd_post nginx.service

if [ -x /usr/sbin/semanage ]; then
    semanage port -a -t http_port_t -p udp 443 2>/dev/null || :
fi
if [ -x /usr/sbin/restorecon ]; then
    restorecon -R %{_sbindir}/nginx %{_sysconfdir}/nginx %{_datadir}/nginx %{_libdir}/nginx %{_localstatedir}/log/nginx %{_localstatedir}/lib/nginx || :
fi

%preun
%systemd_preun nginx.service

%postun
%systemd_postun_with_restart nginx.service

if [ $1 -eq 0 ]; then
    if [ -x /usr/sbin/semanage ]; then
        semanage port -d -t http_port_t -p udp 443 2>/dev/null || :
    fi
fi

%files
%license LICENSE
%{_sbindir}/nginx
%{_mandir}/man8/nginx.8*
%dir %{_datadir}/nginx
%dir %{_datadir}/nginx/modules
%{_datadir}/nginx/html
%dir %{_libdir}/nginx
%dir %{_libdir}/nginx/modules
%{_unitdir}/nginx.service
%{_sysusersdir}/nginx.conf
%config(noreplace) %{_sysconfdir}/logrotate.d/nginx
%dir %{_sysconfdir}/nginx
%dir %{_sysconfdir}/nginx/conf.d
%dir %{_sysconfdir}/nginx/default.d
%{_sysconfdir}/nginx/modules
%config(noreplace) %{_sysconfdir}/nginx/nginx.conf
%config(noreplace) %{_sysconfdir}/nginx/conf.d/default.conf
%config(noreplace) %{_sysconfdir}/nginx/fastcgi.conf
%config(noreplace) %{_sysconfdir}/nginx/fastcgi_params
%config(noreplace) %{_sysconfdir}/nginx/koi-utf
%config(noreplace) %{_sysconfdir}/nginx/koi-win
%config(noreplace) %{_sysconfdir}/nginx/mime.types
%config(noreplace) %{_sysconfdir}/nginx/scgi_params
%config(noreplace) %{_sysconfdir}/nginx/uwsgi_params
%config(noreplace) %{_sysconfdir}/nginx/win-utf
%{_sysconfdir}/nginx/*.default
%attr(0750,nginx,nginx) %dir %{_localstatedir}/log/nginx
%attr(0750,nginx,nginx) %dir %{_localstatedir}/lib/nginx
%attr(0750,nginx,nginx) %dir %{_localstatedir}/lib/nginx/tmp
%attr(0750,nginx,nginx) %dir %{_localstatedir}/lib/nginx/tmp/client_body
%attr(0750,nginx,nginx) %dir %{_localstatedir}/lib/nginx/tmp/proxy
%attr(0750,nginx,nginx) %dir %{_localstatedir}/lib/nginx/tmp/fastcgi
%attr(0750,nginx,nginx) %dir %{_localstatedir}/lib/nginx/tmp/uwsgi
%attr(0750,nginx,nginx) %dir %{_localstatedir}/lib/nginx/tmp/scgi

%files all-modules

%files mod-http-acme
%{_libdir}/nginx/modules/ngx_http_acme_module.so
%{_datadir}/nginx/modules/50-mod-http-acme.conf
%attr(0750,nginx,nginx) %dir %{_localstatedir}/lib/nginx/acme

%files mod-http-brotli
%{_libdir}/nginx/modules/ngx_http_brotli_filter_module.so
%{_libdir}/nginx/modules/ngx_http_brotli_static_module.so
%{_datadir}/nginx/modules/50-mod-http-brotli.conf

%files mod-http-cache-purge
%{_libdir}/nginx/modules/ngx_http_cache_purge_module.so
%{_datadir}/nginx/modules/50-mod-http-cache-purge.conf

%files mod-http-geoip2
%{_libdir}/nginx/modules/ngx_http_geoip2_module.so
%{_datadir}/nginx/modules/50-mod-http-geoip2.conf

%files mod-http-headers-more
%{_libdir}/nginx/modules/ngx_http_headers_more_filter_module.so
%{_datadir}/nginx/modules/50-mod-http-headers-more.conf

%files mod-http-image-filter
%{_libdir}/nginx/modules/ngx_http_image_filter_module.so
%{_datadir}/nginx/modules/50-mod-http-image-filter.conf

%files mod-http-xslt-filter
%{_libdir}/nginx/modules/ngx_http_xslt_filter_module.so
%{_datadir}/nginx/modules/50-mod-http-xslt-filter.conf

%files mod-http-zstd
%{_libdir}/nginx/modules/ngx_http_zstd_filter_module.so
%{_libdir}/nginx/modules/ngx_http_zstd_static_module.so
%{_datadir}/nginx/modules/50-mod-http-zstd.conf

%files mod-stream
%{_libdir}/nginx/modules/ngx_stream_module.so
%{_datadir}/nginx/modules/50-mod-stream.conf

%files mod-stream-geoip2
%{_libdir}/nginx/modules/ngx_stream_geoip2_module.so
%{_datadir}/nginx/modules/60-mod-stream-geoip2.conf

%changelog
* Sat Dec 19 2026 Salman Shafi <hello@salmanshafi.net> - 1.31.10-2
- Include the exact ngx_brotli Brotli submodule source in the RPM build.
- Use a pinned ngx_brotli commit and avoid relying on Git submodules or network access.
- Remove obsolete system Brotli build dependency and avoid changing the global SELinux boolean.

* Wed Dec 09 2026 Salman Shafi <hello@salmanshafi.net> - 1.31.10-1
- Build NGINX Mainline 1.31.10 with AWS-LC 5.15.0, Control API, JSON module, ACME 0.4.2, Brotli, Zstd, GeoIP2 (HTTP & Stream), cache_purge, and headers-more using upstream pkg-oss unit, logrotate, and config sources.

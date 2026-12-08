Name:           ttl
Version:        0.27.2
Release:        1%{?dist}
Summary:        Network diagnostic tool — traceroute/mtr-style TUI with hop stats
License:        MIT OR Apache-2.0
URL:            https://github.com/lance0/ttl
#Git-Clone:     https://github.com/lance0/ttl.git
Source0:        ttl-%{version}.tar.gz
Source1:        vendor.tar.zst

%if 0%{?suse_version}
BuildRequires:  cargo-packaging
BuildRequires:  rust >= 1.88
Requires(post): permissions
Recommends:     bash-completion
ExclusiveArch:  %{rust_arches}
%else
BuildRequires:  cargo
BuildRequires:  rust >= 1.88
ExclusiveArch:  x86_64 aarch64
%endif

%description
Network diagnostic tool that goes beyond traceroute: MTU discovery, NAT
detection, route flap alerts, IX identification, and more.

Provides a real-time TUI with hop statistics, multi-target tracing,
Paris/Dublin traceroute for ECMP path enumeration, ASN/GeoIP enrichment,
and scriptable JSON/CSV/text output.

Requires cap_net_raw capability (or root) for raw socket access.

%prep
%autosetup -a1 -p1 -n %{name}-%{version}

%build
%if 0%{?suse_version}
%{cargo_build}
%else
cargo build --release --offline --locked
%endif

%install
%if 0%{?suse_version}
%{cargo_install}
%else
install -Dm0755 target/release/%{name} %{buildroot}%{_bindir}/%{name}
%endif

%if 0%{?suse_version}
%check
%{cargo_test}
%endif

%if 0%{?suse_version}
%verifyscript
%verify_permissions -e %{_bindir}/%{name}

%post
%set_permissions %{_bindir}/%{name}
%else
%post
# Grant raw socket capability so the tool can run without sudo
if command -v setcap >/dev/null 2>&1; then
    setcap cap_net_raw+ep %{_bindir}/%{name} || true
fi

%postun
if [ $1 -eq 0 ] && command -v setcap >/dev/null 2>&1; then
    setcap -r %{_bindir}/%{name} 2>/dev/null || true
fi
%endif

%files
%doc README.md CHANGELOG.md
%license LICENSE-MIT LICENSE-APACHE
%if 0%{?suse_version}
%verify(not mode caps) %attr(0755,root,root) %caps(cap_net_raw,cap_net_admin=ep) %{_bindir}/%{name}
%else
%{_bindir}/%{name}
%endif

%changelog
* Tue Dec 08 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.27.2-1
- Find mkdir on NixOS for root config saves (#195)
- fix(deps): update serde_json to 1.0.157 (#196)
- Restore pre-AVX2 Linux x86_64 release builds (#198)
- Bump version to v0.27.2

* Sat Dec 05 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.27.1-1
- Preserve config ownership on save (#194)
- Bump version to v0.27.1

* Fri Dec 04 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.27.0-1
- fix(deps): update url for RUSTSEC-2026-0592 (#187)
- chore(deps): bump maxminddb (#186)
- fix(deps): update cookie to 0.18.3 (#188)
- chore(deps): bump the cargo-dependencies group across 1 directory with 5 updates (#191)
- Toggle reverse DNS while tracing (#192)
- Bump version to v0.27.0

* Sun Nov 15 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.26.0-1
- Update quinn-udp to fix security audit failure (#183)
- Keep a valid RFC 5837 object when a malformed one claims its role first (#175)
- PMTUD DF cleanup, PMTUD tick lock, and UDP header-only ICMP quotes (#176)
- Require a sustained run before recording a route flap (#174)
- Bound per-hop responders, the live event log and PeeringDB reads (#178)
- Fix probe accounting across stats reset, added targets and replay events (#179)
- Mark the destination reached on a Port Unreachable from the target (#180)
- Add --pcap packet capture export (#181)
- Code hygiene: drop unused csv crate, document unsafe blocks, audit dead_code allows (#182)
- Bring docs in line with the post-0.25.0 changes (#184)
- Skip CI and audit on docs-only changes (#185)
- Bump version to v0.26.0

* Fri Nov 13 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.25.0-1
- Drop internal issue references from comments and released notes (#172)
- chore(deps): bump the cargo-dependencies group across 1 directory with 4 updates (#170)
- Review batch: CLI validation, replay read-only, export safety, docs and CI (#171)
- Fix -c shutdown accounting across targets and the final IPv6 round (#173)
- Bump version to v0.25.0

* Thu Oct 22 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.24.1-1
- Bump version to v0.25.0
- Release as v0.24.1 instead of v0.25.0

* Sat Oct 17 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.24.0-1
- chore(deps): rustls 0.23.46 + quinn-proto 0.11.19 advisories, supersede #142 (#143)
- Native Windows build: compile and test the crate on Windows (#141)
- Run platform CI for stacked pull requests (#154)
- Reject conflicting output modes and ignored replay options (#148)
- Avoid retaining unused replay events in headless runs (#155)
- Save files atomically and allow larger trusted replay recordings (#157)
- Fix MPLS parsing when ICMP lengths omit quote padding (#144)
- Validate ICMP extension checksums before parsing metadata (#158)
- Keep the add-target input cursor visible for long names (#149)
- Prevent enrichment starvation and cancel stalled lookup batches (#156)
- Handle fragmented HTTP requests on the metrics endpoint (#150)
- Require destination confirmation before reporting a path MTU (#159)
- Show extension indicators and keep hop details readable (#145)
- Include ICMP interface and MPLS details in text reports (#146)
- Correlate ICMPv6 Parameter Problem replies (#160)
- Keep TUI layouts readable and selections visible in small terminals (#151)
- Keep queued TUI input responsive and make Ctrl-C global (#152)
- Improve TUI selection contrast and calm healthy probe history (#153)
- CHANGELOG for the October fix batch (#161)
- Fix correlation, rate-limit, ASN prefix and replay bugs (#163)
- Polish the TUI: one visual language across views (#164)
- Reorganize docs around a short README front door (#162)
- Demo tape: show only the TUI (#165)
- Bump version to v0.24.0

* Fri Sep 18 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.23.0-1
- chore(deps): rustls 0.23.45 (RUSTSEC-2026-0285), unyank chacha20, supersede #133 (#135)
- feat: implement RFC 5837 ICMP interface and next-hop identification (#137)
- chore: add scripts/fakertr, a fake RFC 5837 router for end-to-end smoke tests
- chore(deps): bump the cargo-dependencies group across 1 directory with 2 updates (#136)
- Bump version to v0.23.0

* Tue Aug 25 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.22.0-1
- chore: exclude demo assets (gif/tape) from published crate
- chore(deps): bump the cargo-dependencies group across 1 directory with 12 updates (#125)
- chore(deps): bump rkyv 0.8.16 -> 0.8.18 (RUSTSEC-2026-0233/0234/0235)
- chore(deps): bump the cargo-dependencies group across 1 directory with 3 updates (#127)
- chore: clippy 1.98 nits on master (#130)
- chore(deps): bump lru 0.18.0 -> 0.18.2 (#128)
- perf(tui): skip snapshot+draw when idle (LAN-1222 experiment) (#129)
- chore(tui): make the render fingerprint exhaustive over its inputs (#131)
- Bump version to v0.22.0

* Wed Jul 08 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.21.0-1
- ci: harden workflow coverage and automation (#120)
- ci: stop dependabot from bumping the MSRV rust-toolchain pin
- docs: document the modest-MSRV policy in CONTRIBUTING
- chore: bump crossbeam-epoch to 0.9.20 for RUSTSEC-2026-0204
- feat(update): allow disabling the update check (#110) (#122)
- chore: ignore .last_review_sha (code-review state)
- docs: replace static screenshot with a live TUI demo GIF
- Bump version to v0.21.0

* Tue Jul 07 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.20.2-1
- Bump docker/setup-buildx-action from 3 to 4 (#86)
- Bump docker/metadata-action from 5 to 6 (#87)
- Bump docker/setup-qemu-action from 3 to 4 (#88)
- Bump docker/login-action from 3 to 4 (#89)
- Bump docker/build-push-action from 6 to 7 (#90)
- fix: PMTUD correlation, lock ordering, and enrichment dedup (#104)
- fix: harden unsafe socket code against alignment UB and bad cmsg (#102)
- fix: harden CLI validation against panics and port overflow (#99)
- fix: file security and output hygiene (#103)
- fix: prevent TUI panics on multi-byte input and edge cases (#100)
- fix: prevent arithmetic panics on clock jumps and oversized packets (#101)
- docs: add SAFETY comment to set_ip_hdrincl unsafe block (#111)
- Bump actions/checkout from 6 to 7 (#105)
- Bump actions/cache from 5 to 6 (#106)
- Bump anyhow from 1.0.102 to 1.0.103 (#107)
- Bump clap_complete from 4.6.5 to 4.6.7 (#108)
- Bump maxminddb from 0.28.1 to 0.29.0 (#109)
- test: cover multibyte settings cursor editing (#112)
- fix: propagate IPv6 scope_id through recv/bind paths (LAN-143) (#113)
- fix: parse IPv6 extension headers in quoted error payloads (LAN-144) (#114)
- fix: bound enrichment caches to prevent unbounded memory growth (LAN-145) (#115)
- fix: TUI async polling, replay validation, assert→Result (LAN-150, LAN-181) (#116)
- fix: populate response TTL on macOS/BSD IPv4 (1-byte IP_RECVTTL cmsg) (#117)
- refactor: use PMTUD_MARKER const for the payload marker write (#118)
- fix: cap export filename length to stay within NAME_MAX (#119)
- Bump version to v0.20.2

* Sun Jun 28 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.20.1-1
- Lead Homebrew install with core formula (brew install ttl)
- Bump quinn-proto to 0.11.15 to clear RUSTSEC-2026-0185
- Fix macOS single-hop traces: per-probe send sockets for ICMP/UDP/TCP (#12)
- Roadmap: track TTL send-path correctness follow-ups before next release
- Unify IPv4 send path on IP_HDRINCL (TTL in the IP header) (#12)
- IPv6: per-probe sockets on FreeBSD/NetBSD; remove inter-probe delay (#12)
- Bump version to v0.20.1

* Thu Jun 11 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.20.0-1
- Add Alpine Linux and NixOS install instructions to README
- Bump maxminddb from 0.27.3 to 0.28.1
- Bump clap_complete from 4.6.3 to 4.6.5
- Bump tokio from 1.52.1 to 1.52.3
- Bump serde_json from 1.0.149 to 1.0.150
- Bump getifs from 0.4.0 to 0.6.1
- Merge pull request #75 from lance0/dependabot/cargo/maxminddb-0.28.1
- Merge pull request #77 from lance0/dependabot/cargo/clap_complete-4.6.5
- Merge pull request #79 from lance0/dependabot/cargo/serde_json-1.0.150
- Merge pull request #80 from lance0/dependabot/cargo/getifs-0.6.1
- Merge pull request #78 from lance0/dependabot/cargo/tokio-1.52.3
- Add trace diffing (--diff) and streaming JSON output (--stream-json)
- Merge pull request #81 from lance0/diff-streaming
- Add daemon mode, Prometheus exporter, and official Dockerfile
- Merge pull request #82 from lance0/daemon-prometheus
- Publish multi-arch container images to GHCR on release
- Merge pull request #83 from lance0/ghcr-publish
- Add interactive target selection
- Merge pull request #84 from lance0/interactive-targets
- Use a radix trie for IX prefix lookup
- Merge pull request #85 from lance0/ix-radix-trie
- Bump version to v0.20.0

* Sun May 03 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.19.1-1
- Bump actions/download-artifact from 7 to 8
- Update quinn-proto to fix RUSTSEC-2026-0037
- Fix FreeBSD CI: install ca_root_nss before fetching crates
- Bump socket2 from 0.6.2 to 0.6.3
- Bump tokio from 1.49.0 to 1.50.0
- Bump libc from 0.2.182 to 0.2.183
- Merge pull request #59 from lance0/dependabot/cargo/socket2-0.6.3
- Merge pull request #58 from lance0/dependabot/cargo/tokio-1.50.0
- Merge pull request #60 from lance0/dependabot/cargo/libc-0.2.183
- Merge pull request #55 from lance0/dependabot/github_actions/actions/download-artifact-8
- Bump actions/upload-artifact from 6 to 7
- Merge pull request #56 from lance0/dependabot/github_actions/actions/upload-artifact-7
- Update aws-lc-sys and rustls-webpki to fix security advisories
- Update rustls-webpki to fix RUSTSEC-2026-0098/0099
- Update rustls-webpki to fix RUSTSEC-2026-0104
- Fix clippy 1.95 lints: collapsible_match and unnecessary_sort_by
- Upgrade hickory-resolver to 0.26 to fix RUSTSEC-2026-0118/0119
- Restore Google DNS fallback when system resolver build fails
- Merge pull request #71 from lance0/hickory-0.26-upgrade
- Bump softprops/action-gh-release from 2 to 3
- Merge pull request #69 from lance0/dependabot/github_actions/softprops/action-gh-release-3
- Bump toml from 0.9 to 1.x
- Fix platform-specific clippy warnings
- Merge pull request #72 from SSakutaro/fix/macos-clippy-warnings
- Run clippy on macOS and FreeBSD CI jobs
- Add pre-commit hooks for fmt, clippy, and test
- Lead with cargo install for prek in CONTRIBUTING
- Gate DGRAM ICMP socket helpers off FreeBSD/NetBSD
- Merge pull request #73 from lance0/prek-setup
- Doc sweep before v0.19.1 ship
- Bump version to v0.19.1

* Thu Feb 27 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.19.0-1
- Initial package release

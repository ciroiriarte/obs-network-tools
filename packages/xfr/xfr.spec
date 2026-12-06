Name:           xfr
Version:        0.15.1
Release:        1%{?dist}
Summary:        Modern network bandwidth testing tool with TUI
License:        MIT OR Apache-2.0
URL:            https://github.com/lance0/xfr
Source0:        xfr-%{version}.tar.gz
Source1:        vendor.tar.zst

%if 0%{?suse_version}
BuildRequires:  cargo-packaging
BuildRequires:  rust >= 1.88
ExclusiveArch:  %{rust_arches}
%else
BuildRequires:  cargo
BuildRequires:  rust >= 1.88
ExclusiveArch:  x86_64 aarch64
%endif

%description
Modern network bandwidth testing tool with a live terminal user interface.
A drop-in replacement for iperf3 with additional features:

- TCP, UDP, and QUIC protocol support
- Live TUI with real-time throughput visualization
- Multi-client server with rate limiting and ACL support
- Bidirectional and parallel stream testing
- Path MTU probing and configurable bitrate pacing
- JSON, CSV, and text output for scripting
- HMAC-SHA256 PSK authentication
- mDNS-based local server discovery
- Optional Prometheus metrics export

%prep
%autosetup -a1 -p1 -n %{name}-%{version}

%build
%if 0%{?suse_version}
%{cargo_build}
%else
cargo build --release --offline --locked
%endif

%install
install -Dm0755 target/release/%{name} %{buildroot}%{_bindir}/%{name}
install -Dm0644 docs/%{name}.1 %{buildroot}%{_mandir}/man1/%{name}.1

%files
%doc README.md CHANGELOG.md
%license LICENSE-MIT LICENSE-APACHE
%{_bindir}/%{name}
%{_mandir}/man1/%{name}.1%{ext_man}

%changelog
* Sun Dec 06 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.15.1-1
- fix(deps): patch quinn-udp and rustix security advisories (#320)
- fix(deps): patch url security advisory (#324)
- fix(deps): update cookie to 0.18.3 (#325)
- fix: keep file ownership when saving under sudo (#327)
- build(deps): bump taiki-e/install-action (#321)
- build(deps): bump the rust-dependencies group across 1 directory with 11 updates (#328)
- fix: warn when sudo log setup falls back to a root-owned directory (#329)
- test: allow timer skew in the paced-duration floor (#330)
- build(deps): drop unmaintained humantime and update yanked pin-project-lite (#331)
- Bump version to v0.15.1

* Thu Nov 12 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.15.0-1
- feat: optional tui feature and minimal router release binaries (#311)
- build(deps): bump the rust-dependencies group with 2 updates (#313)
- build(deps): bump taiki-e/install-action (#312)
- fix: QUIC IPv4 bind, PSK MTU probe, mapped-IP ACL/rate-limit, and Prometheus TCP_INFO (#314)
- fix: CLI log-file/max-duration/precedence, TUI settings/theme/elapsed, diff, and -o preflight (#315)
- docs, ci: add aarch64-minimal cross-smoke, deduplicate changelog, and refresh docs (#316)
- fix: honour Ctrl-C during connect and handshake (#318)
- fix: handshake UTF-8 reads, probe-mtu config bitrate, and test coverage (#319)
- fix: keep bidir send TCP_INFO when the receive half fails (#317)
- Bump version to v0.15.0

* Sat Nov 07 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.14.1-1
- build(deps): bump taiki-e/install-action (#301)
- ci: add armv7-unknown-linux-musleabihf release target (#303)
- docs: install on OpenWrt with the static musl binaries (#304)
- test: wait for the PSK handshake before cancelling the infinite PSK test (#305)
- fix: give each server on a host its own mDNS instance name (#306)
- fix: install.sh on ARMv7 and musl-only systems (OpenWrt, Alpine) (#307)
- test: run spawned xfr binaries in an isolated environment (#309)
- fix: clearer QUIC timeout, PSK mismatch and IPv6 connect messages (#310)
- chore: replace chrono with jiff for ISO 8601 timestamps (#308)
- Bump version to v0.14.1

* Sat Oct 31 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.14.0-1
- docs: lead Homebrew installs with core formula
- Merge pull request #272 from lance0/docs/homebrew-core
- fix(deps): update ctutils to 0.4.6 (#275)
- Bump taiki-e/install-action (#269)
- Bump the rust-dependencies group across 1 directory with 7 updates (#274)
- feat: push finalized client metrics with endpoint labels (#277)
- feat: expose directional UDP push metrics (#278)
- fix: accept restricted systemd credential ACLs (#279)
- feat: add operator labels and stable client snapshots (#280)
- test: preserve IPv6 UDP server failure diagnostics (#281)
- fix: report progress for initial control read timeouts (#282)
- test: assert systemd credential uses root-owned ACL layout (#284)
- docs: prepare changelog and README for 0.13.0 (#285)
- fix: push gateway polish before 0.13.0 (#286)
- fix: name the port when the server's listen address is in use (#273) (#283)
- Merge the Unreleased Fixed sections
- fix: clearer wrong-PSK and port-in-use startup errors (#287)
- fix: bound server metric pushes and tidy push gateway output (#288)
- Bump version to v0.13.0
- feat: client port from [client] port or a host:port target (#289)
- fix: QUIC clients give up on a silent server within seconds (#290)
- fix: one discover line per server, no wrong link-local zones (#292)
- fix: PSK mismatch wording, -n durations, zoneless link-local, push retry noise (#293)
- test: run the 64-stream TCP load test in its own binary (#294)
- fix: let UDP receivers drain reordered stragglers before finalizing loss (#291)
- feat: --config, XFR_CONFIG and /etc/xfr/config.toml (#295)
- fix: review follow-ups for QUIC keep-alive, discover link-locals and -n TCP_INFO (#296)
- docs: release prep for 0.14.0 (#297)
- test: avoid occupied ports and bound the legacy UDP fixture (#298)
- fix: preserve completed results after stdout closes (#299)
- fix: raise the QUIC idle timeout to 10 s for high-latency lossy links (#300)
- Bump version to v0.14.0

* Thu Oct 22 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.12.1-1
- Update webpki-roots and rustls-webpki for the emSign distrust
- Bump version to v0.12.1

* Sun Oct 18 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.12.0-1
- chore(deps): bump rustls to 0.23.46 (RUSTSEC-2026-0346..0349)
- Fix Ctrl-C handling across client and server TUIs
- Save preferences and JSON results with atomic replacement
- Improve terminal foreground and dark-theme text readability
- Lock update-check settings controlled by higher-priority overrides
- Keep throughput and help accessible in small terminals
- Bound metrics headers and connection lifetimes
- Make the README a concise entry point to task-oriented docs
- Apply destination permissions when creating temporary saves
- Start the README demo on a populated throughput view
- Preserve errors and final averages in compact client views
- Run native Windows tests and all-target Clippy in CI
- Check destination write access before replacing saved files
- Keep platform guidance accurate across CI improvements
- Resolve hostnames asynchronously inside the connect deadline
- Reject ignored client options and write CSV for --csv -o
- Extract TUI interrupt routing into testable helpers
- Close client Settings when Ctrl-C starts a cancel
- Let the server table shrink before the header and help footer
- Hint help scrolling in the border and restore styled key column
- Theme stream bar dim color and pin default theme to ANSI palette
- Lead client hints with help and keep compact paused rate visible
- Run typos on Markdown-only changes
- Restore dropped CLI details and examples in FEATURES.md
- Correct iperf3 claims in COMPARISON.md
- Re-record the README demo in colour at real-time speed
- Credit iperf3 --json-stream in COMPARISON.md
- Wait for handshake before cancel in cancel-latency test; skip QUIC pacing tests on Windows
- Run Windows Clippy before tests in CI
- Write through existing non-regular save destinations
- Name the destination in save access errors
- Keep the metrics server alive across accept errors
- Drop the post-write chmod in atomic_write
- Sync the parent directory after replacing a save
- Expose atomic_write as a public bytes API
- Make the save_json test detect in-place writes
- Merge pull request #245 from lance0/fix/lan-2268-global-tui-interrupt
- Merge pull request #247 from lance0/fix/lan-2270-theme-readability
- Merge pull request #249 from lance0/fix/lan-2272-small-terminal-layouts
- Merge pull request #248 from lance0/fix/lan-2271-update-check-lock
- Merge pull request #246 from lance0/fix/lan-2269-atomic-saves
- Merge pull request #250 from lance0/fix/lan-2273-metrics-deadlines
- Merge pull request #254 from lance0/fix/lan-2295-dns-connect-timeout
- Merge pull request #255 from lance0/fix/lan-2294-ignored-output-options
- Merge pull request #253 from lance0/ci/lan-2276-native-windows-tests
- Merge pull request #251 from lance0/docs/lan-2274-readme-entry-points
- Merge pull request #252 from lance0/docs/lan-2275-populated-tui-demo
- Save CSV results atomically
- Stop setting SO_REUSEADDR on ephemeral UDP data sockets
- Merge pull request #256 from lance0/fix/udp-ephemeral-port-reuse
- Fold the UDP port-reuse entry into the Unreleased Fixed list
- Re-record the README demo with the help-first footer
- Skip custom-payload UDP tests on Windows pending LAN-2299
- Make the native Windows CI job informational
- Bring the man page in line with the current CLI
- Complete the Unreleased changelog for the merged batch
- Document the new CLI and TUI behavior in FEATURES and SCRIPTING
- Add Windows QUIC pacing and atomic save limits to known issues
- Refresh stale CI and feature notes in ROADMAP and CONTRIBUTING
- Correct the --bitrate and --connect-timeout help text
- Fix the TUI force-exit description and man page option macros
- Merge pull request #257 from lance0/ci/windows-informational
- Note that the Windows CI job is informational
- Merge pull request #258 from lance0/docs/true-up-after-ttl-parity
- Reduce allocation in TUI reporting
- Format Push Gateway metrics directly into the payload
- Merge pull request #259 from lance0/perf/tui-reporting-allocations
- Merge pull request #260 from lance0/perf/pushgateway-formatting
- Aggregate interval gauges without temporary vectors
- Write plain and CSV reports directly into output buffers
- Merge pull request #261 from lance0/perf/interval-aggregation
- Merge pull request #262 from lance0/perf/output-formatting-batch
- Require tempfile 3.10 for Builder::permissions
- Drop the typos CI check
- Document additive library API and UDP socket reuse change for 0.12.0
- Exclude repo-only files from the published crate
- Clarify man page interrupt exit status and escape option hyphens
- Mark bidir direction splits as shipped in v0.11.0 in the roadmap
- Note that atomic saves do not keep owner, ACLs, xattrs or hard links
- Restore the 0.9.18 changelog heading dropped by the 0.9.19 bump
- Overwrite writable files in read-only directories and clarify save errors
- Check the -o destination before starting a client test
- Use a fixed mid grey for default and monochrome secondary text
- Suggest the fix when a client option precedes a subcommand
- Align help descriptions and draw them in body text colour
- Fall back to plain output when stdout or stdin is not a terminal
- Drop change arrows from a locked update-check row in Settings
- Warn about --random with QUIC only when it was given explicitly
- Keep the help hint and a whole rate on tiny client terminals
- Fit the server dashboard header, table and footer to small terminals
- Log the actual new UDP loss per interval in TUI History
- Document that top-level options go before the subcommand
- Merge pull request #263 from lance0/chore/pre-release-fixes-0.12.0
- Merge pull request #264 from lance0/fix/cli-pre-release-0.12.0
- Merge pull request #265 from lance0/fix/tui-pre-release-0.12.0
- Deduplicate the Unreleased changelog after the pre-release merges
- Retire per-test Prometheus series after 16 finished tests
- Close QUIC connections explicitly at test end and on server shutdown
- Warn when a TCP stream carries no data
- Make the TCP send loop yield to the tokio scheduler
- Document the TestResult library API changes in the changelog
- List Server::run_until under the additive library API changes
- Skip the many-streams TCP integration test on Windows
- Merge pull request #266 from lance0/fix/quic-one-off-teardown
- Merge pull request #267 from lance0/fix/lan-2321-tcp-stream-starvation
- Merge pull request #268 from lance0/fix/lan-2322-prometheus-series
- Merge the Unreleased additive library API lines
- Bump version to v0.12.0

* Wed Oct 14 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.11.0-1
- test(quic): cover multi-stream bitrate pacing
- test(quic): make the 2-stream pacing assertion able to fail
- Merge pull request #203 from lance0/test/quic-multi-stream-bitrate-pacing
- build(deps): bump taiki-e/install-action in the github-actions group
- build(deps): update rustls to 0.23.45 (RUSTSEC-2026-0285)
- Merge pull request #206 from lance0/build/rustls-0.23.45
- Merge pull request #205 from lance0/dependabot/github_actions/github-actions-0329a3091d
- build(deps): bump the rust-dependencies group across 1 directory with 4 updates
- docs(changelog): record the dependency refresh and mdns-sd discovery fix
- Merge pull request #207 from lance0/dependabot/cargo/rust-dependencies-9bfc63ae26
- build(deps): bump the github-actions group with 2 updates
- build(deps): bump the rust-dependencies group across 1 directory with 10 updates
- fix: support configurable UDP payload sizes for lower-MTU paths
- ci: quote the UDP regression job name
- fix: pass latest Rust checks and read MTU results from JSON files
- fix: keep JSON summary and stream output parseable
- fix: validate report intervals before starting a test
- fix: validate diff thresholds before comparing results
- fix: preserve loss markers when throughput bars disappear
- Bound QUIC cancellation control writes
- fix: validate and honor server rate-limit windows
- Cancel blocked QUIC download stream opens
- fix: apply timestamp choices to TUI history
- fix: honor explicit server ports equal to the default
- Cancel legacy UDP peer discovery promptly
- fix: scope TUI transport options to the selected protocol
- fix: validate effective address-family settings
- fix: keep settings controls visible in compact terminals
- fix: honor and validate client stream and buffer defaults
- fix: resolve and save theme preferences consistently
- test: place theme regressions alongside CLI and display checks
- Bound QUIC control-stream setup by the handshake timeout
- fix: identify invalid client settings accurately
- Keep diff threshold parsing beside command helpers
- Group protocol restart regressions with TUI key tests
- refactor: group server port tests with source port validation
- refactor: group address family helpers and tests with bind parsing
- fix: fingerprint only visible history timestamps
- Refresh documented network limits and completed TUI behavior
- fix: reject client durations that wrap protocol seconds
- Refresh pinned port assignment after TUI settings edits
- Merge pull request #209 from lance0/dependabot/github_actions/github-actions-9c739112dd
- docs(changelog): record the zero-throughput loss marker fix
- docs(tui): update stall-bar rationale now that zero bars keep their loss underline
- refactor(tui): hash log entries whole in the render fingerprint
- fix(cli): let --json-stream and --csv override a config JSON default
- docs(scripting): describe the one-line --json-stream summary after the interval rows
- docs(changelog): record the parseable JSON output fix
- docs(changelog): record the TUI history timestamp format fix
- test: drop address-family alias matrix duplicated from net.rs
- docs(changelog): record address-family flag and config validation
- docs(changelog): record the TUI transport option scoping fix
- docs(changelog): record bounded QUIC cancellation writes
- fix(cli): name the offending [client] key in config validation errors
- docs(readme): simplify the --interval option row
- docs(changelog): record the report interval validation fix
- docs(changelog): record cancellable QUIC download stream opens
- test: trim redundant stream-count and duration coverage
- docs(changelog): record client default precedence and validation fixes
- docs(features): fix the diff --threshold example
- docs(changelog): record the diff threshold validation fix
- test(tui): drop the compact focus-style test and spell out the arrow width check
- docs(changelog): record the compact settings modal fix
- docs(changelog): record cancellable legacy UDP peer discovery
- docs(changelog): record theme override and persistence fixes
- docs: close the shipped download-mode live-loss item and point -l users at --probe-mtu
- fix: reject active zero rate-limit windows before binding
- test(serve): fail the XFR_PORT child check when it runs no test
- docs(man): describe the serve --port fallback order
- docs(changelog): record the server port precedence fix
- test(serve): run the QUIC control-stream timeout regression on paused time
- docs(changelog): record the bounded QUIC control-stream wait
- fix(client): ignore -l for TCP and QUIC runs instead of failing them
- test: keep the RawControl struct and impl together
- fix(rate-limit): keep the cleanup ticker period non-zero
- docs(man): describe --rate-limit-window units and config fallback
- docs(changelog): record the rate-limit window fix
- docs: record -l/--length in the changelog, features and known issues
- fix(client): keep cancellation responsive and clean up dropped runs
- Merge pull request #214 from lance0/fix/213-udp-payload-size
- Merge pull request #215 from lance0/fix/json-summary-stdout
- Merge pull request #216 from lance0/fix/report-interval-validation
- Merge pull request #217 from lance0/fix/diff-threshold-validation
- Merge pull request #218 from lance0/fix/tui-zero-throughput-loss-marker
- Merge pull request #219 from lance0/fix/quic-cancel-write-timeout
- Merge pull request #220 from lance0/fix/rate-limit-window-validation
- Merge pull request #221 from lance0/fix/quic-download-open-cancel
- Merge pull request #222 from lance0/fix/tui-history-timestamps
- Merge pull request #223 from lance0/fix/server-port-precedence
- Merge pull request #224 from lance0/fix/legacy-udp-discovery-cancel
- Merge pull request #225 from lance0/fix/tui-protocol-options
- Merge pull request #226 from lance0/fix/address-family-validation
- Merge pull request #227 from lance0/fix/tui-compact-settings
- Merge pull request #228 from lance0/fix/client-run-drop-cleanup
- Merge pull request #229 from lance0/fix/parallel-stream-precedence
- Merge pull request #230 from lance0/fix/explicit-default-theme
- Merge pull request #231 from lance0/fix/quic-control-stream-timeout
- Clarify report sampling and negotiated protocol extensions
- Merge pull request #232 from lance0/docs/current-network-limitations
- docs(changelog): drop the -l clause from the TUI transport-options entry
- Merge branch 'master' into dependabot/cargo/rust-dependencies-ccd8dedc82
- Merge pull request #212 from lance0/dependabot/cargo/rust-dependencies-ccd8dedc82
- fix(tui): resolve zero-copy per run after a settings protocol switch
- docs(changelog): record the October dependency refresh
- feat(tui): report test status to the terminal via OSC 7501
- fix(tui): keep OSC 7501 docs and test fixtures lint-clean
- Merge pull request #233 from lance0/fix/tui-protocol-switch-state
- refactor(tui): remove the unused ProgressBar widget
- Merge pull request #234 from lance0/feat/osc-7501-program-status
- Merge pull request #235 from lance0/chore/remove-unused-progress-bar
- fix(udp): report UDP send errors to the client
- fix(udp): warn once per stream on repeated send failures
- fix(serve): report single-port UDP setup failures once
- test(client): wait for the progress queue to fill instead of a fixed sleep
- Merge pull request #237 from lance0/fix/udp-reverse-send-errors
- fix(net): honor IPv6 zone IDs for link-local hosts
- Merge pull request #240 from lance0/test/full-progress-queue-wait
- Merge pull request #239 from lance0/fix/ipv6-zone-ids
- fix(server): keep stalled control writes from blocking test lifecycle
- test(control): use a spelling-safe Unicode frame fixture
- fix(server): keep timed tests at their usual interval count
- refactor(server): name the post-completion report flush deadline
- refactor(server): let Reporting report its own active duration
- test(server): pin the post-pause deadline to its sub-tick instant
- fix(server): wait for the QUIC Result to be acknowledged before closing
- Merge pull request #236 from lance0/fix/server-control-backpressure
- feat(udp): report bidirectional receiver quality and stream splits
- refactor(tui): drop per-stream byte splits the stream panel never reads
- test(client): reattach the bidir overlay doc comment to its test
- fix(output): keep bidir UDP plain rows fixed-width and within 80 columns
- docs: drop stale bidir loss note from ROADMAP, flag CSV column count change
- docs(scripting): list lost_percent in the streaming udp_send/udp_recv objects
- test(protocol): size-check 128-stream results with bidir splits populated
- docs(changelog): note that measured zero UDP jitter is now reported
- fix(tui): keep per-stream UDP jitter when the final result arrives
- Merge pull request #238 from lance0/feat/udp-bidir-directional-stats
- fix(serve): send UDP from the address the client targeted
- Merge pull request #242 from lance0/fix/udp-reply-source-address
- fix(udp): repair reordered packet loss and deduplicate arrivals
- test(udp): add a netns regression for reordering reported as loss
- test(udp): differential-check the packet tracker over long reordered streams
- Merge pull request #241 from lance0/fix/udp-reordered-packet-loss
- refactor(stats): keep UDP progress counters behind the per-stream lock
- fix(udp): hold far-future sequence jumps until a second packet confirms them
- Merge pull request #243 from lance0/fix/udp-tracker-hardening
- fix(output): wrap bidir per-stream summary split to fit 80 columns
- fix(output): print bidir CSV interval jitter at the jitter_ms column's precision
- test: give the QUIC one-off server 5 s to exit
- docs(changelog): add a Library API section and correct unreleased entries
- docs(known-issues): document QUIC collapse under reordering and update UDP refusal output
- docs(man): mention OSC 7501 terminal status reporting
- docs(architecture): add missing modules to the source tree
- docs(readme): document serve --preset and the [[presets]] config table
- Merge pull request #244 from lance0/chore/release-prep-0.11.0
- Bump version to v0.11.0

* Sat Sep 05 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.10.1-1
- fix(discover): clamp mDNS hostname to 63-byte DNS labels
- test(discover): ignore live mDNS multicast unless opted in
- fix(discover): keep hostname sanitizer clippy-clean without discovery
- build(deps): refresh lockfile (quinn-proto 0.11.17)
- docs(changelog): drop wording that trips crate-ci/typos
- fix(discover): only warn when the hostname is really too long
- test(discover): straddle a char boundary in the truncation test
- chore: ignore WATCHDOG.yml
- Merge pull request #195 from lance0/fix/194-mdns-hostname-label
- fix: server, tui, and transport reliability improvements post-#195
- Merge pull request #196 from lance0/fix/audit-improvements-post-195
- fix(main): arm the terminal guard before the alternate screen
- fix(serve): skip the immediate first stats tick
- fix(tui): average throughput by bytes over elapsed
- fix(tui): render the sparkline into its allotted chunk
- fix(tui): only claim a connection once a peer answers
- docs(changelog): record the TUI sweep fixes
- feat(quic): implement bitrate pacing for QUIC transport (LAN-1497)
- fix(serve): point the interval-timer comment at the right function
- fix(tui): mark heavy loss without inverting the bar
- Merge pull request #197 from lance0/fix/tui-polish-and-review-nits
- Merge pull request #200 from lance0/fix/mono-heavy-loss-marker
- Merge pull request #198 from lance0/fix/lan-1497-quic-bitrate-pacing
- fix(tui): quiet the title, block-glyph progress bar, 80-column footer
- fix(tui): separate the throughput graph from the transfer bar
- docs(assets): re-record the TUI polish captures at 1216x768
- Merge pull request #201 from lance0/fix/tui-taste-polish
- docs: correct claims invalidated by the QUIC pacing and TUI work
- Merge pull request #202 from lance0/docs/pre-release-audit
- Bump version to v0.10.1

* Tue Sep 01 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.10.0-1
- docs: true up the roadmap and comparisons against the mid-2026 landscape
- build(deps): bump the rust-dependencies group with 4 updates (#164)
- build(deps): bump taiki-e/install-action from 2 to 2.85.5 (#163)
- perf(tui): skip redraws when the render fingerprint is unchanged
- fix(tui): harden render fingerprint caching
- test(tcp): satisfy the Rust 1.98 chunks lint
- perf(tui): skip unchanged server dashboard frames
- fix(quic): admit all 128 data streams
- perf(udp): smooth high-rate pacing batches
- fix(config): reject unusable existing files
- fix(udp): reject stale feedback snapshots
- perf(udp): remove per-packet receive timers
- fix(config): protect embedded PSKs
- fix(auth): validate library PSKs before I/O
- fix(rate-limit): serialize cleanup with admission
- fix(tcp): report Linux cwnd in bytes
- fix(auth): bind PSK permissions to opened file
- Merge pull request #172 from lance0/perf/lan-1226-tui-dirty-skip
- Merge pull request #178 from lance0/perf/server-tui-dirty-skip
- Merge pull request #183 from lance0/fix/quic-128-stream-capacity
- Merge pull request #179 from lance0/perf/udp-pacing-schedule
- Merge pull request #175 from lance0/fix/config-load-fail-closed
- Merge pull request #177 from lance0/fix/udp-feedback-freshness
- Merge pull request #182 from lance0/perf/udp-receive-timer
- Merge pull request #180 from lance0/fix/config-psk-permissions
- Merge pull request #181 from lance0/fix/psk-validation-boundaries
- Merge pull request #176 from lance0/fix/rate-limit-cleanup-race
- Merge pull request #185 from lance0/fix/linux-cwnd-bytes
- Merge pull request #186 from lance0/fix/psk-file-path-race
- build(deps): bump taiki-e/install-action from 2.85.5 to 2.87.0 (#173)
- build(deps): bump crate-ci/typos from 1.48.0 to 1.49.1 (#174)
- build(deps): bump the rust-dependencies group across 1 directory with 7 updates (#171)
- chore(dev): streamline maintainer workflow
- Merge pull request #187 from lance0/chore/maintainer-qol
- test(net): tolerate UDP packet loss in dual-stack check
- Merge pull request #190 from lance0/fix/dualstack-udp-test-flake
- build(deps): update typos and preserve MSRV check
- Merge pull request #191 from lance0/chore/dependabot-msrv-guard
- docs: correct security ACL and metrics contracts
- build(deps): bump uuid in the rust-dependencies group across 1 directory
- Merge pull request #192 from lance0/docs/correct-maintainer-contracts
- Merge branch 'master' into dependabot/cargo/rust-dependencies-8d2c85db1c
- Merge pull request #188 from lance0/dependabot/cargo/rust-dependencies-8d2c85db1c
- fix(quic): bind PSK auth to TLS session
- Merge pull request #193 from lance0/fix/quic-psk-channel-binding
- Bump version to v0.10.0

* Sat Aug 01 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.9.25-1
- fix(tui): stop reverse-video loss marking from inverting the sparkline
- docs: before/after recordings of the sparkline loss-marking fix
- Merge pull request #162 from lance0/fix/93-sparkline-reversed-artifact
- Bump version to v0.9.25

* Fri Jul 31 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.9.24-1
- fix(tui): make the monochrome theme survive sunlight, encode loss without hue
- Merge pull request #160 from lance0/feat/158-monochrome-glare
- fix(tui): bound quit on a dead control channel and show the wait
- docs: changelog entry for bounded dead-link quit
- Merge pull request #161 from lance0/fix/159-quit-dead-link
- Bump version to v0.9.24

* Thu Jul 30 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.9.23-1
- fix(tui): rate-limit sparkline bars against control-channel backlog flushes
- test: wait out the bar-flush guard in the live-loss e2e path
- Merge pull request #150 from lance0/fix/93-sparkline-flush-burst
- deps: unify control-channel crypto on one RustCrypto generation
- Merge pull request #151 from lance0/fix/lan-582-crypto-ecosystem
- feat: transfer a fixed number of bytes with -n/--bytes
- fix(-n): cap sendfile at the claimed length, and show byte progress in the TUI
- Merge pull request #152 from lance0/feat/n-bytes-test-by-amount
- fix(tui): drive -u -R progress from a local clock, not server Intervals
- fix(tui): stop the -u -R local metronome once the timed test ends
- Merge pull request #153 from lance0/fix/93-download-local-metronome
- feat(cli): group --help output into sections
- chore: remove dead code and harden auth-path error handling
- fix(output): surface live loss in scripted output when interval reports stall
- docs: changelog entry for grouped --help
- fix(client): suppress UDP/QUIC send-error noise on graceful teardown
- docs: changelog entry for teardown send-error suppression
- Merge pull request #154 from lance0/fix/upload-scripted-stall-rows
- Merge pull request #157 from lance0/fix/teardown-error-noise
- Merge pull request #155 from lance0/feat/grouped-help
- Merge pull request #156 from lance0/chore/dead-code-unwrap-audit
- docs: tick shipped roadmap items (PRs #154-#157)
- Bump version to v0.9.23

* Sat Jul 25 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.9.22-1
- ci(release): verify GHCR image after publish, document docker decoupling
- ci: harden the PR pipeline
- Merge pull request #135 from lance0/ci/hardening
- ci(release): build release binaries with --locked
- ci: migrate cross builds to cargo-zigbuild (fix aarch64 glibc failures)
- ci: verify cross-built binary ABI and fail loudly on missing binary
- ci: pin zig / cargo-zigbuild / cross to known-good versions
- Merge pull request #136 from lance0/ci/zigbuild
- docs: fix stale ROADMAP CI note and Cyrillic homoglyph in verify script [skip ci]
- deps: bump crossbeam-epoch 0.9.18 -> 0.9.20 (RUSTSEC-2026-0204)
- feat(update): allow disabling the update check (LAN-235)
- fix(update): let config.toml override a stale prefs toggle
- docs(update): document the opt-out and fix the example config
- Merge pull request #137 from lance0/lancey3/lan-235-feature-allow-disabling-update-check
- docs: animated TUI demo GIF as the README preview
- Merge pull request #138 from lance0/docs/demo-gif
- build: exclude the demo GIF and tape from the published crate
- feat(config): add client transport defaults
- fix(tui): satisfy stable clippy
- Merge pull request #139 from lance0/feat/client-config-parity
- ci: compile Windows paths
- Merge pull request #140 from lance0/ci/windows-cargo-check
- ci: add typo checks
- ci: trim typos allowlist
- Merge pull request #141 from lance0/ci/typos-check
- deps: bump spin 0.9.8 -> 0.9.9 (0.9.8 yanked)
- fix(udp): live jitter in download mode reads the client's receiver stats
- Merge pull request #146 from lance0/fix/143-udp-reverse-live-jitter
- ci: add cargo-deny job (LAN-231)
- Merge pull request #147 from lance0/ci/lan-231-batch2
- deps: take all semver-compatible updates (dependabot #144, minus crypto pair)
- Merge pull request #148 from lance0/deps/compatible-updates
- Bump version to v0.9.22

* Tue Jul 07 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.9.21-1
- Bump actions/checkout from 6 to 7
- Bump actions/cache from 5 to 6
- Bump the rust-dependencies group across 1 directory with 6 updates
- fix(tcp): resume partial regular writes and zero-copy sends from correct offset
- refactor(zerocopy): make send_chunk one-shot and caller-owned offset
- Merge pull request #113 from lance0/fix/tcp-integrity-and-server-leak
- fix(server): always clean up active_tests entry and metrics on test error/cancel
- Revert "fix(server): always clean up active_tests entry and metrics on test error/cancel"
- fix(server): always clean up active_tests entry and metrics on test error/cancel
- Merge pull request #114 from lance0/fix/cleanup-active-tests-on-abort-v2
- fix(server,stats,diff): aggregate final TCP info, round RTT averages, flag zero-baseline regressions
- Merge pull request #115 from lance0/fix/result-stats-correctness
- fix(output,ci,install): harden output and release paths
- Merge pull request #116 from lance0/fix/harden-output-and-release
- fix(auth,serve,cli): LAN-158 and LAN-171 security hardening
- Merge pull request #117 from lance0/fix/security-hardening-batch
- fix(protocol,probe,net): LAN-167 + LAN-168 protocol/probe validation
- Merge pull request #118 from lance0/fix/protocol-probe-validation
- fix(tui,config,main): LAN-163 + LAN-173 TUI/preset polish
- Merge pull request #119 from lance0/fix/tui-preset-polish
- fix(misc): LAN-172 low-risk cleanups batch
- Merge pull request #120 from lance0/fix/misc-low-risk-cleanups
- fix(protocol,tcp): harden version and receive teardown
- test(integration): clean up stale rate-limit timeout comment
- Merge pull request #121 from lance0/fix/tcp-version-compat
- Merge pull request #122 from lance0/fix/misc-low-risk-cleanups
- Merge pull request #109 from lance0/dependabot/github_actions/actions/checkout-7
- Merge pull request #111 from lance0/dependabot/github_actions/actions/cache-6
- Merge pull request #112 from lance0/dependabot/cargo/rust-dependencies-0543a7c382
- chore: ignore local review marker
- docs: align roadmap and changelog with current work
- ci: skip markdown-only changes
- fix: address post-release review regressions (#123)
- fix: LAN-161 pause channel closure busy-loop and unawaited QUIC tasks (#124)
- feat: PSK sessions require AEAD-protected control channels (LAN-159)
- fix(control-crypto): write plaintext control frames in a single write
- Merge pull request #126 from lance0/lan-159-protected-control
- Fix cancel/pause latency and UDP burst after resume (LAN-160 v2)
- test(udp): fix macos paced resume test
- Merge pull request #129 from lance0/lan-160-v2
- Fix dual-stack V6ONLY inconsistency and DSCP dual-stack (LAN-169)
- fix: control-stream desync via dedicated reader task (LAN-229)
- ci: make MPTCP skip explicit and visible on standard runners (LAN-174)
- fix(net): surface unexpected dual-stack DSCP errors
- fix(net): tolerate unsupported IPv4 TOS on macOS IPv6 sockets
- Merge pull request #130 from lance0/lan-169
- Merge pull request #134 from lance0/lan-174
- Merge pull request #132 from lance0/lan-229
- fix: pause-aware duration clock in senders and server stats (LAN-230)
- fix(pause): exclude paused time from control clocks
- Merge pull request #133 from lance0/lan-230
- fix: cancel-sender-drop busy-loops and MPTCP validation (LAN-170)
- fix(quic): reschedule tee after divert-only receive batches
- Merge pull request #131 from lance0/lan-170
- Bump version to v0.9.21

* Wed Jun 24 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.9.20-1
- Bump docker/setup-buildx-action from 3 to 4 (#103)
- Bump docker/login-action from 3 to 4 (#104)
- Bump docker/setup-qemu-action from 3 to 4 (#105)
- Bump docker/build-push-action from 6 to 7 (#106)
- Bump docker/metadata-action from 5 to 6 (#107)
- Bump version to v0.9.20

* Mon Jun 15 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.9.19-1
- Add safe TUI restart controls
- Merge pull request #108 from lance0/feature-100-tui-restart-clean
- Bump version to v0.9.19

* Fri Jun 12 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.9.18-1
- CI: cross-build aarch64-gnu on PRs to catch old-glibc link failures
- Release: publish multi-arch container image to GHCR
- Enable zero-copy TCP sends by default
- Relax MPTCP 10-stream CI threshold to 17 Mbps
- Merge pull request #90 from lance0/mptcp-ci-threshold
- Merge pull request #89 from lance0/zerocopy-default-on
- Fix bidir UDP download-half inflation in split reporting
- Merge pull request #92 from lance0/fix-udp-bidir-accounting
- Add path-MTU probe mode: --probe-mtu (#64)
- Merge pull request #94 from lance0/feature-64-mtu-probe
- Decouple TUI sparkline cadence from control-channel Interval arrival
- Add changelog entry for the sparkline stall fix (#93)
- Merge pull request #95 from lance0/fix-93-sparkline-cadence
- Bump version to v0.9.17
- Roadmap: sync with v0.9.16/v0.9.17, add untracked gaps from surface audit
- Add single-port UDP data plane behind single_port_udp_v1 (#63)
- Add integration coverage for single-port UDP (#63)
- Add changelog entry for single-port UDP (#63)
- Make the single-port UDP self-test match the production topology
- Merge pull request #96 from lance0/feature-63-single-port-udp
- Add per-direction split columns to CSV interval output (#56 family)
- Add --connect-timeout, QUIC ignored-flag warnings, client hello logging
- Merge pull request #97 from lance0/quic-warnings-and-hello-logging
- Merge pull request #98 from lance0/csv-bidir-columns
- Propagate --tcp-nodelay to the server via TestStart
- Merge pull request #99 from lance0/tcp-nodelay-propagation
- Roadmap: check off the polish batch (PRs #97-#99)
- Recalibrate the control-channel skew test to target collapse, not rhythm
- Docs: catch user-facing docs up to single-port UDP and recent flags
- Bump version to v0.9.18

* Thu Jun 11 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.9.16-1
- ROADMAP: link -R UDP throughput follow-up to #81
- Add zero-copy TCP sends via sendfile (-Z/--zerocopy, issue #33)
- Document --zerocopy: README, FEATURES, man page, ROADMAP, CHANGELOG
- Merge pull request #87 from lance0/zerocopy-sendfile
- Bump the rust-dependencies group across 1 directory with 10 updates
- Fix -R UDP reporting sender-side rate as throughput (#81)
- Merge pull request #88 from lance0/fix-81-reverse-udp-accounting
- Merge pull request #86 from lance0/dependabot/cargo/rust-dependencies-97a9360ef7
- Bump version to v0.9.15
- zerocopy: use raw memfd_create syscall instead of glibc wrapper
- Bump version to v0.9.16

* Mon May 04 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.9.14-1
- Bump the rust-dependencies group with 2 updates
- Set TCP_NODELAY on the control connection (#70 follow-up)
- Merge pull request #77 from lance0/udp-live-progress-fix
- Merge pull request #76 from lance0/dependabot/cargo/rust-dependencies-d3cbfb49c5
- Add CI regression test for #70 control-channel bunching
- Merge pull request #78 from lance0/control-channel-skew-ci
- Address Copilot review on test-control-channel-skew.sh
- Merge pull request #79 from lance0/copilot-pr78-followups
- Bump version to v0.9.13
- Apply MissedTickBehavior::Skip to server interval timers
- Add UdpFeedbackPacket type with length-first framing
- Negotiate udp_feedback_v1 capability in client and server hello
- Server: emit UDP receiver feedback at 2 Hz when capability negotiated
- Client: receive UDP feedback, aggregate across streams, surface as live loss
- Add Docker repro harness for issue #70 saturation pattern
- Bump version to 0.9.14
- Surface udp_feedback_v1 freshness through non-TUI output
- File udp-feedback-v1 follow-ups into ROADMAP and KNOWN_ISSUES
- UdpProgressFilter: atomic CAS gate via fetch_update
- Gate UDP feedback to upload-only and exclude from bytes_received
- Feedback consumer: break on cancel-sender-dropped
- ROADMAP: correct HMAC-feedback follow-up wording
- Address follow-up review findings: omit baseline + ROADMAP wording
- Documentation sweep for v0.9.14 (udp_feedback_v1)
- Doc tightening: scope claims to what's actually shipped
- Merge pull request #80 from lance0/udp-feedback-v1

* Sun May 03 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.9.12-1
- Add TUI render fuzzing to the testing roadmap
- Add pre-commit hooks for fmt/clippy/test
- Merge pull request #74 from lance0/pre-commit-hooks
- Bump the rust-dependencies group with 15 updates
- Adapt to hmac 0.13 / rand 0.10 trait reorganizations
- Merge pull request #71 from lance0/dependabot/cargo/rust-dependencies-a6148eac20
- Apply -w to UDP SO_SNDBUF / SO_RCVBUF on both ends (#70 follow-up)
- Surface UDP setsockopt failures, fix CLI help wording
- Attempt both UDP setsockopts even if one fails (#70 follow-up)
- Doc/test polish on UDP -w propagation
- Rename set_one_buffer test to match what it actually pins
- Add fake-setter tests for the partial-failure contract
- Merge pull request #75 from lance0/udp-window-propagation
- Bump version to v0.9.12

* Fri May 01 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.9.11-1
- TUI: live UDP loss + sparkline severity tint + jitter relabel (#70, #72)
- Address review on UDP TUI clarity (#70, #72)
- Align final UDP loss accounting with the live path (#70, #72)
- Match em-dash placeholder in comments to the rendered double-hyphen
- Merge pull request #73 from lance0/udp-tui-clarity
- Bump version to v0.9.11

* Thu Apr 23 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.9.10-1
- Race send-loop write against cancel and deadline
- Address Copilot review: cleaner cancel handling, sleep_until, regression tests
- Merge pull request #59 from lance0/send-loop-write-race
- Force MP_FASTCLOSE on MPTCP teardown via connect(AF_UNSPEC)
- Address PR #67 review: receive-path suppression + cleanup
- Detect MPTCP via MPTCP_INFO fallback for pre-6.10 kernels
- Merge pull request #67 from lance0/mptcp-close-investigation
- Revert "Merge pull request #67 from lance0/mptcp-close-investigation"
- Merge pull request #68 from matttbe/mptcp-reset
- TUI: keep elapsed time live through data gaps; show server version
- Address adversarial review findings
- Bump rustls-webpki 0.103.12 → 0.103.13 for RUSTSEC-2026-0104
- TUI jitter line shows latest + smoothed together (#48 follow-up)
- Stop writing elapsed from on_progress
- Sanitize server-advertised version before rendering
- Merge pull request #69 from lance0/tui-live-tick
- Bump version to v0.9.10

* Tue Apr 21 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.9.9-1
- Smooth TUI jitter reading over a 10-second rolling window (#48)
- CHANGELOG entry for #48 jitter smoothing
- Show authoritative final jitter on completed screen
- Add targeted tests for jitter display state transition
- CHANGELOG: document running vs completed jitter labels
- Add max jitter and packet size to UDP summary
- Test max jitter tracking and cross-stream aggregation
- Merge pull request #58 from lance0/jitter-rolling-window
- Accept bare integers as seconds for duration arguments
- Default to kernel TCP autotuning, propagate -w to server
- Reject zero-duration rate-limit window
- Merge pull request #65 from lance0/parse-duration-bare-seconds
- Validate window size before setsockopt; refresh socket-buffer docs
- Merge pull request #66 from lance0/autotune-by-default
- Log server receive errors once (issue #54)
- Sync docs with tonight's fixes
- Address final pre-release review findings
- Documentation polish before v0.9.9
- Bump version to v0.9.9

* Sat Apr 18 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.9.8-1
- Remove drain-on-cancel from TCP receive path (#55)
- Update docs for #54 teardown fix and #35 early exit summary
- Add issue #56 (split bidir send/recv reporting) to roadmap
- Split send/recv reporting in bidir tests (#57)
- Bump version to v0.9.8

* Fri Apr 17 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.9.7-1
- Update rustls-webpki 0.103.9 → 0.103.10 (RUSTSEC-2026-0049)
- Bump softprops/action-gh-release from 2 to 3
- Update rustls-webpki 0.103.10 → 0.103.12 (RUSTSEC-2026-0098, RUSTSEC-2026-0099)
- Display summary on early exit (Ctrl+C), propagate DSCP to server
- Merge pull request #52 from lance0/dependabot/github_actions/softprops/action-gh-release-3
- Fix formatting
- Fix clippy manual_checked_ops lint (Rust 1.95)
- Fix clippy collapsible_match_arms lint (Rust 1.95)
- Merge pull request #53 from lance0/early-exit-summary
- Bump version to v0.9.7

* Thu Mar 19 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.9.6-1
- Expand roadmap with market research findings
- Add --dscp flag and omit_secs config support
- Update docs for --dscp, --cport TCP, and omit_secs config
- Show per-interval jitter in TUI stream bars and plain text output (#48)
- Fix UDP plain text: suppress rtx for UDP, aggregate jitter across streams
- Add interval output tests for TCP/UDP split, clarify --dscp help text
- Merge pull request #49 from lance0/quick-wins
- Bump version to v0.9.6

* Wed Mar 18 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.9.5-1
- Document full config reference and Windows config path (#43)
- Add config omit_secs and help grouping to roadmap (#43)
- Added a flake for both package and devshell.
- Use version from the toml file in nix flake
- Merge pull request #46 from deephack1982/master
- Add Nix installation instructions to README
- Add TCP --cport support for data-stream source port pinning (#44)
- Merge pull request #47 from lance0/tcp-cport-data-streams
- Bump version to v0.9.5

* Thu Mar 12 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.9.4-1
- Add --no-mdns flag to disable mDNS service registration (#41)
- Show delta retransmits in plain text interval reports (#36)
- Fix retransmit delta baseline during omit/quiet intervals, add no_mdns config support
- Bump version to v0.9.4

* Wed Mar 11 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.9.3-1
- Fix QUIC dual-stack, add server --bind, server random payloads (#38, #39, #34)
- Fix server random payload on single-port TCP reverse (#34)
- Bump version to v0.9.3

* Sat Mar 07 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.9.2-1
- Collapse v0.9.0 into v0.9.1 changelog (v0.9.0 was never released)
- Limit single-port handshake fanout, adapt server read timeout per peer (#32)
- Add acknowledgments for matttbe, update zero-copy roadmap
- Add --random flag for random payload data (#34)
- Default to random payloads, add --zeros opt-out (#34)
- Add fq_codel to namespace test qdiscs, document queue limitation (#32)
- Fix Windows build: gate pacing helper on linux (#37)
- Add Windows build fix to unreleased changelog (#37)
- Add early-exit summary and delta rtx to roadmap (#35, #36)
- Bump version to v0.9.2

* Fri Mar 06 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.9.1-1
- Add graceful shutdown send errors to roadmap polish items
- Add eget, AUR, and Terminal Trove to README
- Add pkgsrc to See Also section
- Add MPTCP support (--mptcp flag, Linux 5.6+)
- Fix review findings for MPTCP
- Update docs for MPTCP support
- Server auto-MPTCP: always try MPTCP listeners, silent fallback to TCP
- Fix MPTCP label, per-stream retransmit reporting, and teardown race
- Fix MPTCP fallback detection after error wrapping, document API break
- Add MPTCP to README headline
- Suppress expected teardown errors: peer-close near deadline, cancel
- Add ConnectionAborted to teardown classifier, suppression counters
- Fix stale docs: MPTCP usage section, comparison accuracy, resolved items
- Add MPTCP network namespace CI test
- Bump actions/download-artifact from 7 to 8
- Bump actions/upload-artifact from 6 to 7
- Fix JoinHandle panic (#24) and final TCP_INFO reporting (#26)
- Add sender-side TCP_INFO assertions to MPTCP CI test
- Clarify TCP Info labels, fix high stream count limit (#25, #26)
- Use kernel SO_MAX_PACING_RATE for TCP pacing on Linux (#30)
- Fix low-bitrate pacing and harden SO_MAX_PACING_RATE tests
- MPTCP support, kernel TCP pacing, teardown fixes (#24, #25, #26, #30)
- Merge pull request #27 from lance0/dependabot/github_actions/actions/download-artifact-8
- Merge pull request #28 from lance0/dependabot/github_actions/actions/upload-artifact-7
- Update dependencies (semver-compatible)
- Clarify kernel pacing MPTCP limitation and global bitrate behavior
- Bump version to v0.9.0
- Release v0.9.0
- Harden teardown for high stream counts, fix pacing rate width (#25, #32)
- Bump version to v0.9.1

* Thu Feb 27 2026 Ciro Iriarte <ciro.iriarte+software@gmail.com> - 0.8.0-1
- Initial package release

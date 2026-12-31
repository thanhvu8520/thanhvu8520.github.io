#!/usr/bin/env python3
"""Builds en/index.html (English), vi/index.html (Vietnamese) and index.html (the bare address, English too). Edit the text below, then run: python3 src/build.py"""
import re
import setups
from hashlib import md5
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSS = md5((ROOT / "style.css").read_bytes()).hexdigest()[:8]    # so browsers fetch the new styles after a change
ME = md5((ROOT / "img/me.jpg").read_bytes()).hexdigest()[:8]    # the same for the portrait
MAIL, TEL, TEL_SHOWN = "thanhvu8520@gmail.com", "+84359810198", "+84 35 981 0198"

SITES = [("lhb", "LHBdesign", "https://lhbdesign.studio/"), ("saigon60s", "Saigon ’60s", "https://saigon60s.co.nz/"),
         ("laccorner", "Lạc Corner", "https://laccorner.com/"), ("taxationhouse", "Taxation House", "https://taxationhouse.com.au/"),
         ("promax", "ProMax Group", "https://promaxgroup.com.vn/"), ("ava", "AVA Agency", "https://avaagency.vn/")]

EN = dict(
    lang="en", base="", title="Vu Le Thanh, system administrator and developer",
    desc="System administrator and freelance developer in Da Nang, Vietnam. Servers, code, maintenance and security, handled by one person.",
    skip="Skip to content", menu="menu", theme=("Switch to ", "light", "dark"), nav=[("about", "about"), ("skills", "skills"), ("experience", "experience"), ("work", "work"), ("plan", "how we start"), ("contact", "contact")],
    lead="System administrator who also writes the code. I set up the server, build what runs on it, and stay to look after both.",
    sub="Four years in IT. Based in Da Nang, Vietnam, working with clients in Vietnam and abroad.",
    cta="Email me", me="Portrait of Vu Le Thanh", about_h="About me",
    about=["Your all-in-one tech partner: I handle both full-stack development and server infrastructure, so you never have to worry about who to call when issues arise.",
           "While I leverage AI to accelerate delivery, human accountability comes first. Nothing goes live without passing rigorous tests, staging validation, and my personal browser check."],
    exp_h="Experience",
    exp_intro="Four years in IT. Today I do two jobs side by side.",
    exp=[("System administrator", "Software company, full-time",
          [("Network", "A pair of routers that cover for each other, several internet lines, VLANs and VPN."),
           ("Firewall", "Checked every rule on the router pair and wrote a change plan, with tests and a way back."),
           ("Security", "Browser security settings based on the CIS benchmark, tried on a small group first. Testing Wazuh."),
           ("Access control", "Rights by role, taken back when someone leaves or changes project."),
           ("Monitoring and incidents", "Find the cause from Grafana data. Slowed a 42-panel dashboard from a refresh every 5 seconds to once a minute to cut the load."),
           ("Email", "Found a DKIM signing key in DNS that no longer matched, a fault that can send mail to spam.")]),
         ("Freelance developer", "Clients in Vietnam, Australia and New Zealand",
          [("Websites", "Five WordPress sites, from design to maintenance."),
           ("VPS setup", "Wrote a script that takes a fresh Ubuntu server to a firewall, automatic security updates and Docker in one command."),
           ("Desktop app", "Runs on Windows, with automatic tests and builds.")])],
    skills_h="What I look after",
    skills=[("Servers and hosting", "Ubuntu VPS, Docker, reverse proxies, cPanel, Cloudflare, DNS, HTTPS"),
            ("Code", "Node.js, TypeScript, Python, Bash, SQL, Next.js, React, WordPress, Electron"),
            ("Security", "Firewalls, two-factor sign-in, access rights in Google Workspace, SPF, DKIM, DMARC"),
            ("Monitoring", "Grafana, Prometheus, Loki, alerts to Telegram"),
            ("Network", "MikroTik, VLAN, WireGuard, UniFi"),
            ("AWS and DevOps, junior level", "GitHub Actions, EC2, S3, IAM, Lambda, Terraform, Ansible")],
    plan_h="If you hand me your server",
    plan=[("First", "I list what you have: servers, domains, certificates, accounts, and who holds each password. Everything stays in your name."),
          ("Set up", "A clean VPS with key-only sign-in, only the ports it needs, Docker, HTTPS and automatic security updates."),
          ("Protect", "Daily backups off the server, one test restore, and alerts for downtime, disk space and expiring certificates."),
          ("Every month", "Updates, a backup check, and a short written report of what changed.")],
    model_h="Sample setups",
    model_intro="What I would propose for five common needs. These are examples, not a client’s system.",
    model_tab="Business website", model_when="One server, easy to look after, enough for most companies.", ui=("Previous", "Next", "Pause", "Play"),
    d=dict(alt="Visitors pass through Cloudflare to the live server, which holds the HTTPS proxy, the website and the database. New code is tested, goes to a staging copy, and reaches the live server after the client approves. The live server sends backups to another provider and is monitored.",
           v=("Visitors", ["phone, computer"]), cf=("Cloudflare", ["DNS, caching,", "blocks bad traffic"]), live="Live server", live2="key sign-in over VPN, web ports only",
           px=("HTTPS proxy", ["certificates"]), app=("Website", ["in Docker"]), db=("Database", ["not public"]), bk=("Backups", ["daily, encrypted,", "another provider"]),
           git=("New code", ["on GitHub"]), ci=("Tests, build", ["automatic, with a", "security scan"]), st=("Staging copy", ["same setup, private address"]), ok="you approve", short=["alerts to me", "and to you"], mon=("Monitoring", ["downtime, disk, certificate:", "alerts to me and to you"])),
    model=["Filters bad traffic before it reaches the server.", "Each part runs separately.", "The database is closed to the internet.", "You see every change before it goes live.", "Restores are tested, not only backups.", "Alerts for downtime, disk space and certificates."],
    sec_h="Website security",
    sec=[("Edge", "Cloudflare blocks attack traffic and repeated sign-in attempts. The server accepts web traffic only from Cloudflare."),
         ("Server", "No password sign-in. Admin access only through a VPN, and security updates install themselves."),
         ("Website", "Two-factor sign-in for admins. Passwords and keys are kept out of the code."),
         ("Data", "The website’s database account has only the rights it needs. One backup copy can’t be deleted from the server."),
         ("If something happens", "Alerts for unusual sign-ins and changed files. Then isolate, restore, replace the keys and report to you.")],
    work_h="Some things I’ve built", work_intro="Six live websites, for a sense of my style and the kind of businesses I’ve worked with. On the WordPress sites I did all of it: design, build, hosting and maintenance.",
    work=["Architecture visualisation studio. Next.js, admin panel, hosting, backups.", "Vietnamese restaurant in New Zealand. WordPress.", "Interior design in Vietnam. WordPress.",
          "Accountants for small businesses in Australia. WordPress.", "Environmental and solar contractor in Da Nang. WordPress.", "Film production for hotels and resorts in Vietnam. WordPress."],
    end_h="Contact", end="Tell me what you’re running now and what worries you about it. I’ll tell you what I would do first.",
    dl=("Email", "Phone"))

VI = dict(
    lang="vi", base="../", title="Vu Le Thanh, quản trị hệ thống và lập trình",
    desc="Quản trị hệ thống và lập trình viên tự do tại Đà Nẵng. Máy chủ, code, bảo trì và bảo mật, một người lo trọn.",
    skip="Tới nội dung chính", menu="menu", theme=("Chuyển sang nền ", "sáng", "tối"), nav=[("about", "giới thiệu"), ("skills", "kỹ năng"), ("experience", "kinh nghiệm"), ("work", "sản phẩm"), ("plan", "cách bắt đầu"), ("contact", "liên hệ")],
    lead="Quản trị hệ thống, và cũng là người viết code. Tôi dựng máy chủ, làm ra thứ chạy trên đó, rồi ở lại chăm sóc cả hai.",
    sub="Bốn năm làm IT. Sống ở Đà Nẵng, làm việc với khách hàng trong và ngoài nước.",
    cta="Gửi email", me="Ảnh chân dung Vu Le Thanh", about_h="Về tôi",
    about=["Một người lo trọn phần công nghệ cho bạn: tôi làm cả lập trình full-stack lẫn hạ tầng máy chủ, nên khi có sự cố, bạn không phải băn khoăn nên gọi ai.",
           "Tôi dùng AI để làm nhanh hơn, nhưng người chịu trách nhiệm vẫn là tôi. Không có gì được lên thật nếu chưa qua kiểm thử kỹ, bản chạy thử và chính tôi mở trình duyệt kiểm tra."],
    exp_h="Kinh nghiệm",
    exp_intro="Bốn năm làm IT. Hiện tôi làm song song hai vai trò.",
    exp=[("Quản trị hệ thống", "Công ty phần mềm, toàn thời gian",
          [("Mạng", "Cặp router dự phòng cho nhau, nhiều đường internet, VLAN và VPN."),
           ("Firewall", "Kiểm tra từng rule trên cặp router, viết kế hoạch sửa kèm cách kiểm tra và cách quay lại."),
           ("Bảo mật", "Cấu hình bảo mật trình duyệt theo chuẩn CIS, thử trên nhóm nhỏ trước. Đang thử nghiệm Wazuh."),
           ("Kiểm soát truy cập", "Phân quyền theo vai trò, thu hồi khi nghỉ việc hoặc chuyển dự án."),
           ("Giám sát và sự cố", "Tìm nguyên nhân từ số liệu Grafana. Giảm nhịp tải bảng theo dõi 42 ô từ 5 giây xuống 1 phút một lần để bớt tải."),
           ("Email", "Tìm ra khóa ký DKIM trên DNS không còn khớp, lỗi có thể khiến thư rơi vào thư rác.")]),
         ("Lập trình viên tự do", "Khách hàng ở Việt Nam, Úc và New Zealand",
          [("Website", "Năm website WordPress, từ thiết kế đến bảo trì."),
           ("Dựng VPS", "Viết script đưa máy chủ Ubuntu mới đến lúc có tường lửa, tự cập nhật bảo mật và Docker chỉ bằng một lệnh."),
           ("Ứng dụng desktop", "Chạy trên Windows, có kiểm thử và build tự động.")])],
    skills_h="Những gì tôi phụ trách",
    skills=[("Máy chủ và hosting", "VPS Ubuntu, Docker, reverse proxy, cPanel, Cloudflare, DNS, HTTPS"),
            ("Code", "Node.js, TypeScript, Python, Bash, SQL, Next.js, React, WordPress, Electron"),
            ("Bảo mật", "Tường lửa, đăng nhập hai lớp, phân quyền Google Workspace, SPF, DKIM, DMARC"),
            ("Giám sát", "Grafana, Prometheus, Loki, cảnh báo qua Telegram"),
            ("Mạng", "MikroTik, VLAN, WireGuard, UniFi"),
            ("AWS và DevOps, mức fresher", "GitHub Actions, EC2, S3, IAM, Lambda, Terraform, Ansible")],
    plan_h="Nếu bạn giao máy chủ cho tôi",
    plan=[("Đầu tiên", "Tôi lập danh sách những gì bạn đang có: máy chủ, tên miền, chứng chỉ, tài khoản, và ai giữ mật khẩu nào. Tất cả vẫn đứng tên bạn."),
          ("Dựng", "Một VPS sạch, chỉ đăng nhập bằng khóa, chỉ mở cổng cần dùng, có Docker, HTTPS và tự cập nhật bảo mật."),
          ("Bảo vệ", "Backup hằng ngày ra ngoài máy chủ, một lần khôi phục thử, và cảnh báo khi web ngừng chạy, ổ đĩa đầy hoặc chứng chỉ sắp hết hạn."),
          ("Hằng tháng", "Cập nhật, kiểm tra backup, và một báo cáo ngắn về những gì đã thay đổi.")],
    model_h="Mô hình mẫu",
    model_intro="Cách tôi sẽ đề xuất cho năm nhu cầu thường gặp. Đây là ví dụ, không phải hệ thống của khách hàng nào.",
    model_tab="Website doanh nghiệp", model_when="Một máy chủ, dễ chăm sóc, đủ cho phần lớn công ty.", ui=("Trước", "Sau", "Tạm dừng", "Tự chạy"),
    d=dict(alt="Khách truy cập đi qua Cloudflare tới máy chủ chính, nơi có proxy HTTPS, website và cơ sở dữ liệu. Code mới được kiểm thử, lên bản chạy thử, và chỉ lên máy chủ chính khi khách hàng duyệt. Máy chủ chính gửi backup sang nhà cung cấp khác và được giám sát.",
           v=("Khách truy cập", ["điện thoại, máy tính"]), cf=("Cloudflare", ["DNS, bộ nhớ đệm,", "chặn truy cập xấu"]), live="Máy chủ chính", live2="vào bằng khóa qua VPN, chỉ mở cổng web",
           px=("Proxy HTTPS", ["chứng chỉ"]), app=("Website", ["trong Docker"]), db=("Dữ liệu", ["chỉ nội bộ"]), bk=("Backup", ["hằng ngày, mã hóa,", "nhà cung cấp khác"]),
           git=("Code mới", ["trên GitHub"]), ci=("Kiểm thử, build", ["tự động, kèm", "quét lỗ hổng"]), st=("Bản chạy thử", ["cấu hình giống hệt, địa chỉ riêng"]), ok="bạn duyệt", short=["báo cho tôi", "và bạn"], mon=("Giám sát", ["web, ổ đĩa, chứng chỉ:", "báo cho tôi và bạn"])),
    model=["Lọc truy cập xấu trước khi tới máy chủ.", "Mỗi phần chạy tách riêng.", "Cơ sở dữ liệu không mở ra internet.", "Bạn xem mọi thay đổi trước khi lên thật.", "Có thử khôi phục, không chỉ sao lưu.", "Báo khi web ngừng, đầy ổ đĩa, sắp hết chứng chỉ."],
    sec_h="Bảo mật website",
    sec=[("Vòng ngoài", "Cloudflare chặn tấn công và việc dò mật khẩu. Máy chủ chỉ nhận truy cập web đi qua Cloudflare."),
         ("Máy chủ", "Không đăng nhập bằng mật khẩu. Chỉ quản trị qua VPN, bản vá bảo mật tự cài."),
         ("Website", "Quản trị viên đăng nhập hai lớp. Mật khẩu và khóa không nằm trong code."),
         ("Dữ liệu", "Tài khoản database của website chỉ có đúng quyền cần dùng. Có một bản backup mà từ máy chủ không xóa được."),
         ("Khi có sự cố", "Cảnh báo khi có đăng nhập lạ hoặc file bị thay đổi. Sau đó cô lập, khôi phục, đổi khóa và báo cáo cho bạn.")],
    work_h="Vài thứ tôi đã làm", work_intro="Sáu website đang chạy, để bạn hình dung phong cách của tôi và những doanh nghiệp tôi từng làm cùng. Các website WordPress do tôi làm trọn: thiết kế, dựng trang, hosting và bảo trì.",
    work=["Studio diễn họa kiến trúc. Next.js, trang quản trị, hosting, backup.", "Nhà hàng Việt ở New Zealand. WordPress.", "Thiết kế nội thất tại Việt Nam. WordPress.",
          "Kế toán cho doanh nghiệp nhỏ ở Úc. WordPress.", "Nhà thầu môi trường và điện mặt trời tại Đà Nẵng. WordPress.", "Sản xuất phim cho khách sạn, resort tại Việt Nam. WordPress."],
    end_h="Liên hệ", end="Hãy kể tôi nghe bạn đang chạy những gì và lo nhất điều gì. Tôi sẽ nói việc mình sẽ làm đầu tiên.",
    dl=("Email", "Điện thoại"))


def box(x, y, w, h, part, n=None, cls="b"):
    """One box: a title, its small lines, and the number that the list below explains."""
    name, lines = part
    ty = y + h / 2 - (len(lines) * 19) / 2 + 5
    out = f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}"/><text class="t" x="{x + w / 2}" y="{ty}">{escape(name)}</text>'
    out += "".join(f'<text class="s" x="{x + w / 2}" y="{ty + 20 + i * 18}">{escape(l)}</text>' for i, l in enumerate(lines))
    return out + (dot(x + w, y, n) if n else "")


def dot(x, y, n):
    return f'<circle class="n" cx="{x}" cy="{y}" r="13"/><text class="nt" x="{x}" y="{y + 5}">{n}</text>'


def way(d, cls="w"):
    return f'<path class="{cls}" d="{d}" marker-end="url(#{"ga" if "g" in cls else "a"})"/>'


MARKS = '<defs><marker id="a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="8" markerHeight="8" orient="auto"><path d="M0 0L8 4L0 8z" class="am"/></marker><marker id="ga" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="8" markerHeight="8" orient="auto"><path d="M0 0L8 4L0 8z" class="ag"/></marker></defs>'


def wide(d):
    e = escape
    o = [f'<svg class="dia wide" viewBox="0 0 1100 470" role="img" aria-label="{e(d["alt"])}">', MARKS]
    o.append(f'<rect class="f" x="410" y="16" width="440" height="220"/><text class="t l" x="430" y="46">{e(d["live"])}</text><text class="s l" x="430" y="67">{e(d["live2"])}</text>' + dot(850, 16, 2))
    o += [box(1, 100, 160, 92, d["v"]), box(202, 100, 164, 92, d["cf"], 1), box(430, 100, 116, 92, d["px"]), box(572, 100, 116, 92, d["app"]), box(714, 100, 116, 92, d["db"], 3), box(906, 100, 180, 92, d["bk"], 5)]
    o += [box(1, 350, 160, 92, d["git"]), box(202, 350, 164, 92, d["ci"]), box(410, 350, 310, 92, d["st"], 4, "b dash"), box(876, 350, 210, 92, d["mon"], 6)]
    o += [way("M161 146H200"), way("M366 146H428"), way("M546 146H570"), way("M688 146H712"), way("M850 146H904"), way("M161 396H200"), way("M366 396H408"),
          way("M565 350V238", "w g"), f'<text class="t l go" x="581" y="299">{e(d["ok"])}</text>', way("M790 236V396H874")]
    return "".join(o) + "</svg>"


def narrow(d):
    """The same setup, stacked for phones."""
    e = escape
    o = [f'<svg class="dia narrow" viewBox="0 0 340 1010" role="img" aria-label="{e(d["alt"])}">', MARKS.replace('id="a"', 'id="a2"').replace('id="ga"', 'id="ga2"')]
    o += [box(60, 1, 220, 66, d["v"]), way("M170 67V101"), box(60, 103, 220, 84, d["cf"], 1), way("M170 187V233")]
    o.append(f'<rect class="f" x="1" y="235" width="324" height="358"/><text class="t l" x="18" y="264">{e(d["live"])}</text><text class="s l" x="18" y="285">{e(d["live2"])}</text>' + dot(325, 235, 2))
    o += [box(60, 306, 206, 66, d["px"]), way("M163 372V398"), box(60, 400, 206, 66, d["app"]), way("M163 466V492"), box(60, 494, 206, 66, d["db"], 3)]
    o += [way("M80 593V637"), box(1, 639, 156, 92, d["bk"], 5), way("M250 593V637"), box(177, 639, 148, 92, (d["mon"][0], d["short"]), 6)]
    o += [box(1, 790, 156, 72, d["git"]), way("M157 826H175"), box(177, 790, 148, 72, d["ci"]), way("M250 862V906"), box(30, 908, 295, 72, d["st"], 4, "b dash")]
    o.append(f'<text class="t l go" x="30" y="1003">→ {e(d["ok"])} → {e(d["live"])}</text>')
    return "".join(o).replace("url(#a)", "url(#a2)").replace("url(#ga)", "url(#ga2)") + "</svg>"


ICON = '<svg class="ico {0}" viewBox="0 0 24 24" aria-hidden="true">{1}</svg>'
SUN = ICON.format("to-light", '<circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2.6M12 18.9v2.6M2.5 12h2.6M18.9 12h2.6M5.3 5.3l1.8 1.8M16.9 16.9l1.8 1.8M5.3 18.7l1.8-1.8M16.9 7.1l1.8-1.8"/>')
MOON = ICON.format("to-dark", '<path d="M20 14.2A8.3 8.3 0 0 1 9.8 4a8.3 8.3 0 1 0 10.2 10.2z"/>')


# Chat apps on the same phone number. Logos: Simple Icons (CC0), src/icons/.
CHATS = [("WhatsApp", f"https://wa.me/{TEL[1:]}"), ("Zalo", f"https://zalo.me/{TEL[1:]}"),
         ("Viber", f"viber://chat?number=%2B{TEL[1:]}"), ("Telegram", f"https://t.me/{TEL}")]
SPRITE = '<svg style="display:none" aria-hidden="true">' + "".join(f'<symbol id="i-{n.lower()}" viewBox="0 0 24 24"><path d="{d}"/></symbol>' for n, _ in CHATS
                                  for d in re.findall(r' d="([^"]+)"', (ROOT / f"src/icons/{n.lower()}.svg").read_text())) + "</svg>"
PHONE = (f'<span class="phone"><a href="tel:{TEL}">{TEL_SHOWN}</a><span class="chats">' + "".join(
    f'<a href="{u}" title="{n}" aria-label="{n}"' + (' target="_blank" rel="noopener"' if u.startswith("http") else "") + f'><svg viewBox="0 0 24 24" aria-hidden="true"><use href="#i-{n.lower()}"/></svg></a>'
    for n, u in CHATS) + "</span></span>")


ARROW = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="{0}"/></svg>'
DRAW = setups.drawings(box, dot, way, MARKS, escape)


def slides(t):
    """All sample setups in one row that scrolls sideways. It works by swiping alone; the script adds the buttons and the automatic turn."""
    e, more = escape, setups.VI if t["lang"] == "vi" else setups.EN
    items = [(t["model_tab"], t["model_when"], wide(t["d"]) + narrow(t["d"]), t["model"])] + [(d["tab"], d["when"], "".join(f(d)), d["legend"]) for f, d in zip(DRAW, more)]
    tabs = "".join(f'<button type="button"{" aria-current=true" if i == 0 else ""}>{e(x[0])}</button>' for i, x in enumerate(items))
    prev, nxt, pause, play = t["ui"]
    ctl = (f'<button type="button" class="prev" aria-label="{prev}" title="{prev}">{ARROW.format("M15 5l-7 7 7 7")}</button>'
           f'<button type="button" class="play" aria-label="{pause}" title="{pause}" data-pause="{pause}" data-play="{play}">{ARROW.format("M9 6v12M15 6v12")}{ARROW.format("M8 5.5v13l10.500-6.500z")}</button>'
           f'<button type="button" class="next" aria-label="{nxt}" title="{nxt}">{ARROW.format("M9 5l7 7-7 7")}</button>')
    row = "".join(f'<li><h3 class="sr">{e(n)}</h3><p class="when">{e(w)}</p><figure>{svg}</figure><ol class="legend">{"".join(f"<li>{e(x)}</li>" for x in xs)}</ol></li>' for n, w, svg, xs in items)
    return f'<div class="slides full"><div class="pick" hidden><div class="tabs">{tabs}</div><div class="ctl">{ctl}</div></div><ul class="track" tabindex="0" aria-label="{e(t["model_h"])}">{row}</ul></div>'


SLIDE_JS = """
const box=document.querySelector(".slides"),track=box.querySelector(".track"),tabs=[...box.querySelectorAll(".tabs button")],play=box.querySelector(".play"),wideOk=matchMedia("(min-width:1021px)"),calm=matchMedia("(prefers-reduced-motion:reduce)");
const SECONDS=10;let at=0,step=1,left=SECONDS,on=true,seen=false,goal=null,tries=0;
/* On phones the drawings differ in height, so the row takes the height of the one in view. */
const fit=()=>track.style.height=wideOk.matches?"":track.children[at].offsetHeight+"px";
const go=i=>{at=goal=i;tries=0;left=SECONDS;tabs.forEach((b,k)=>k==i?b.setAttribute("aria-current","true"):b.removeAttribute("aria-current"));track.scrollTo({left:i*track.clientWidth,behavior:calm.matches?"auto":"smooth"})};
const run=v=>{on=v;left=SECONDS;box.classList.toggle("off",!v);play.title=v?play.dataset.pause:play.dataset.play;play.setAttribute("aria-label",play.title)};
const auto=()=>play.hidden=!wideOk.matches||calm.matches;auto();wideOk.addEventListener("change",auto);calm.addEventListener("change",auto);
box.querySelector(".pick").hidden=false;
tabs.forEach((b,i)=>b.addEventListener("click",()=>{run(false);go(i)}));
box.querySelector(".prev").addEventListener("click",()=>{run(false);go((at+tabs.length-1)%tabs.length)});
box.querySelector(".next").addEventListener("click",()=>{run(false);go((at+1)%tabs.length)});
play.addEventListener("click",()=>run(!on));
track.addEventListener("pointerdown",()=>{goal=null;run(false)});track.addEventListener("wheel",e=>{if(Math.abs(e.deltaX)>Math.abs(e.deltaY)){goal=null;run(false)}},{passive:true});
/* Changing the height while the row is still moving would stop it halfway, so this waits until it has settled. */
const settle=()=>{const i=Math.round(track.scrollLeft/track.clientWidth);
/* A quick second click can be swallowed by the end of the first move: ask again instead of giving up. */
if(goal!=null&&i!=goal&&tries++<3){track.scrollTo({left:goal*track.clientWidth,behavior:calm.matches?"auto":"smooth"});return}
goal=null;if(i!=at){at=i;left=SECONDS;tabs.forEach((b,k)=>k==i?b.setAttribute("aria-current","true"):b.removeAttribute("aria-current"))}fit()};
let still;if("onscrollend" in window)track.addEventListener("scrollend",settle);else track.addEventListener("scroll",()=>{clearTimeout(still);still=setTimeout(settle,300)},{passive:true});
let width=track.clientWidth;addEventListener("resize",()=>{fit();if(track.clientWidth!=width){width=track.clientWidth;track.scrollTo({left:at*width,behavior:"instant"})}});
fit();document.fonts.ready.then(fit);
new IntersectionObserver(x=>seen=x[0].isIntersecting,{threshold:.4}).observe(track);
/* Turns one way, then back. Waits while someone is pointing at a drawing, using the keyboard here, or looking elsewhere. */
setInterval(()=>{if(!on||play.hidden||!seen||document.hidden||track.matches(":hover")||box.querySelector(":focus-visible:not(.play)"))return;if(--left>0)return;if(!tabs[at+step])step=-step;go(at+step)},1000);
"""


def page(t):
    e = escape
    b = t["base"]
    url = f"https://thanhvu8520.github.io/{t['lang']}/"  # the bare address shows English and names /en/ as its real one
    en_href, vi_href = f'{t["base"]}en/', f'{t["base"]}vi/'
    links = "".join(f'<li><a href="#{i}">{escape(n)}</a></li>' for i, n in t["nav"])
    cur = lambda l: ' aria-current="page"' if l == t["lang"] else ""
    return f"""<!doctype html>
<html lang="{t['lang']}" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['desc'])}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="https://thanhvu8520.github.io/en/">
<link rel="alternate" hreflang="vi" href="https://thanhvu8520.github.io/vi/">
<link rel="alternate" hreflang="x-default" href="https://thanhvu8520.github.io/">
<meta property="og:type" content="profile"><meta property="og:url" content="{url}">
<meta property="og:title" content="{e(t['title'])}"><meta property="og:description" content="{e(t['desc'])}">
<meta property="og:image" content="https://thanhvu8520.github.io/img/og.png"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0f1512">
<script>try{{if(localStorage.theme=="light"){{document.documentElement.dataset.theme="light";document.querySelector("[name=theme-color]").content="#f4f6f2"}}}}catch(e){{}}</script>
<link rel="icon" href="{b}img/icon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600&amp;family=JetBrains+Mono:wght@400;500&amp;display=swap">
<link rel="stylesheet" href="{b}style.css?v={CSS}">
</head>
<body>
{SPRITE}
<a class="skip" href="#about">{e(t['skip'])}</a>
<header class="wrap">
<nav><details class="menu"><summary>{e(t['menu'])}</summary><ul>{links}</ul></details><ul class="bar">{links}</ul>
<div class="langs"><button class="theme" type="button" hidden>{SUN}{MOON}<span class="sr">{e(t["theme"][0])}<span class="to-light">{e(t["theme"][1])}</span><span class="to-dark">{e(t["theme"][2])}</span></span></button><a href="{en_href}" lang="en" hreflang="en" title="English"{cur('en')}>EN</a><a href="{vi_href}" lang="vi" hreflang="vi" title="Tiếng Việt"{cur('vi')}>VI</a></div></nav>
<div class="hero">
<h1>Vu Le Thanh</h1>
<img class="me" src="{t['base']}img/me.jpg?v={ME}" alt="{e(t['me'])}" width="640" height="800">
<div><p class="lead">{e(t['lead'])}</p>
<p class="sub">{e(t['sub'])}</p>
<p class="act"><a class="btn" href="mailto:{MAIL}">{e(t['cta'])}</a>{PHONE}</p></div>
</div>
</header>
<main>
<section id="about"><div class="wrap"><h2>{e(t['about_h'])}</h2><div class="about">{''.join(f'<p>{e(p)}</p>' for p in t['about'])}</div></div></section>
<section id="skills"><div class="wrap"><h2>{e(t['skills_h'])}</h2><dl class="tools">
{''.join(f'<div><dt>{e(h)}</dt><dd>{e(x)}</dd></div>' for h, x in t['skills'])}
</dl></div></section>
<section id="experience"><div class="wrap"><h2>{e(t['exp_h'])}</h2><div><p class="intro lead2">{e(t['exp_intro'])}</p><div class="layers exp">
{''.join(f'<div class="layer"><div><h3>{e(n)}</h3><p class="muted">{e(o)}</p></div><ul>{"".join(f"<li><b>{e(h)}</b>{e(x)}</li>" for h, x in xs)}</ul></div>' for n, o, xs in t['exp'])}
</div></div></div></section>
<section id="work"><div class="wrap"><h2>{e(t['work_h'])}</h2><div><p class="intro muted">{e(t['work_intro'])}</p><div class="work">
{''.join(f'<a href="{u}" target="_blank" rel="noopener"><img src="{b}img/{k}.jpg" alt="" width="720" height="450" loading="lazy"><h3>{e(n)}</h3><p>{e(x)}</p></a>' for (k, n, u), x in zip(SITES, t['work']))}
</div></div></div></section>
<section id="plan"><div class="wrap"><h2>{e(t['plan_h'])}</h2><div><ol class="plan">
{''.join(f'<li><b>{e(h)}</b><span>{e(x)}</span></li>' for h, x in t['plan'])}
</ol></div></div></section>
<section id="model"><div class="wrap"><h2>{e(t['model_h'])}</h2><p class="intro lead2">{e(t['model_intro'])}</p>
{slides(t)}
<h3 class="sec">{e(t['sec_h'])}</h3><dl class="tools sec">{''.join(f'<div><dt>{e(h)}</dt><dd>{e(x)}</dd></div>' for h, x in t['sec'])}</dl></div></section>
<section id="contact" class="end"><div class="wrap"><h2>{e(t['end_h'])}</h2><div><p class="big">{e(t['end'])}</p>
<dl><dt>{t['dl'][0]}</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd><dt>{t['dl'][1]}</dt><dd>{PHONE}</dd></dl></div></div></section>
</main>
<script>
const root=document.documentElement,btn=document.querySelector(".theme");const tip=()=>btn.title=btn.innerText.trim();btn.hidden=false;tip();
btn.addEventListener("click",()=>{{const t=root.dataset.theme=="light"?"dark":"light";root.dataset.theme=t;document.querySelector("[name=theme-color]").content=t=="light"?"#f4f6f2":"#0f1512";tip();try{{localStorage.theme=t}}catch(e){{}}}});
document.querySelectorAll(".menu a").forEach(a=>a.addEventListener("click",()=>a.closest("details").open=false));{SLIDE_JS}</script>
</body>
</html>
"""


(ROOT / "index.html").write_text(page(EN))
(ROOT / "en").mkdir(exist_ok=True)
(ROOT / "en/index.html").write_text(page({**EN, "base": "../"}))
(ROOT / "vi").mkdir(exist_ok=True)
(ROOT / "vi/index.html").write_text(page(VI))
print("built index.html, en/index.html and vi/index.html")

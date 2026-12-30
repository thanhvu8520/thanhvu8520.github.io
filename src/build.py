#!/usr/bin/env python3
"""Builds index.html (English) and vi/index.html (Vietnamese). Edit the text below, then run: python3 src/build.py"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PORTRAIT = escape((ROOT / "src/portrait.txt").read_text().rstrip("\n"))
MAIL, TEL, TEL_SHOWN = "thanhvu8520@gmail.com", "+84359810198", "+84 35 981 0198"

SITES = [("lhb", "LHBdesign", "https://lhbdesign.studio/"), ("saigon60s", "Saigon ’60s", "https://saigon60s.co.nz/"),
         ("laccorner", "Lạc Corner", "https://laccorner.com/"), ("taxationhouse", "Taxation House", "https://taxationhouse.com.au/"),
         ("promax", "ProMax Group", "https://promaxgroup.com.vn/"), ("ava", "AVA Agency", "https://avaagency.vn/")]

EN = dict(
    lang="en", base="", title="Vu Le Thanh, system administrator and developer",
    desc="System administrator and freelance developer in Da Nang, Vietnam. Servers, code, maintenance and security, handled by one person.",
    skip="Skip to content", nav=[("about", "about"), ("skills", "skills"), ("how", "how I work"), ("work", "work"), ("contact", "contact")],
    portrait="Portrait of Vu Le Thanh drawn in text characters",
    lead="System administrator who also writes the code. I set up the server, build what runs on it, and stay to look after both.",
    sub="Four years in IT. Based in Da Nang, Vietnam, working with clients in Vietnam and abroad.",
    cta="Email me", about_h="About me",
    about=["I work as a system administrator. My days are routers, Wi-Fi, laptops, accounts, and the dashboards that tell me when one of them needs attention. I’m now growing into DevOps, starting with AWS.",
           "I also take on freelance work: websites, web apps and desktop apps. Doing both changes how I build. I know what the server can take because I set it up, and I know what the app needs because I wrote it. When something breaks, you don’t have to work out whether to call the developer or the hosting person.",
           "I build with AI coding tools and I’m open about that. They make me faster. They don’t decide what goes live: tests, a staging copy and my own check in the browser do."],
    skills_h="What I look after",
    skills=[("Servers and hosting", "Ubuntu VPS, Docker, reverse proxies, cPanel, Cloudflare, DNS, HTTPS.", "Wrote a setup script that takes a fresh Ubuntu VPS to firewall, automatic security updates and Docker in one command."),
            ("Code", "Node.js, TypeScript, Python, Bash and SQL. Next.js and React for the web, WordPress, Electron for Windows apps, MariaDB and Supabase for data.", "Rebuilt an architecture studio’s WordPress site in Next.js, with an admin panel its staff use to publish projects."),
            ("AWS and DevOps, junior level", "GitHub Actions for tests and builds. Learning EC2, S3, IAM, Lambda, Terraform and Ansible.", "Updated a Python Lambda that turns monitoring data into a report and saves it to S3. A colleague wrote the Terraform and Ansible around it, and I’m learning from that code."),
            ("Security", "Firewalls, two-factor sign-in, access rights, SPF, DKIM and DMARC for email. Testing Wazuh.", "Found a mail-signing key in DNS that no longer matched the server, a fault that can send a company’s email to spam."),
            ("Monitoring", "Grafana, Prometheus, Loki, alerts to Telegram.", "Slowed a 42-panel network dashboard from a refresh every 5 seconds to every minute, because the monitoring itself had become the load."),
            ("Office network", "MikroTik routers, VLANs, WireGuard VPN, UniFi Wi-Fi.", "Tracked a fault where only Windows laptops lost internet on one network, ruling out the line and the router first."),
            ("People and devices", "Google Workspace, Mac device management, new accounts and access.", "Walked colleagues who aren’t technical through enrolling their own laptop, one screen at a time.")],
    how_h="How I work",
    how=[("Every risky step has a way back", "When I moved LHBdesign off WordPress, the script to undo the move was ready before the move. If a new release fails its health check, the old one comes back by itself."),
         ("You see it before the public does", "Changes go to a staging address first. They go live once you have looked at them and said yes."),
         ("A backup counts once it has been restored", "Copies are encrypted and kept away from the server. I test the restore, not only the backup."),
         ("You get plain answers", "What is done, what isn’t, and what I need from you. If I’m not sure about something, I tell you.")],
    plan_h="If you hand me your server",
    plan=[("First", "I list what you have: servers, domains, certificates, accounts, and who holds each password. Everything stays in your name."),
          ("Set up", "A clean VPS with key-only sign-in, only the ports it needs, Docker, HTTPS and automatic security updates."),
          ("Protect", "Daily backups off the server, one test restore, and alerts for downtime, disk space and expiring certificates."),
          ("Every month", "Updates, a backup check, and a short written report of what changed.")],
    dia_cap="A sample setup for one business website. It is an example, not a client’s system.",
    d=dict(v="visitors", cf="Cloudflare", cf2="DNS, filtering", vps="your VPS", fw="firewall", px="HTTPS proxy", app="website", db="database", bk="backups", bk2="another place", enc="daily, encrypted", al="alerts", al2="to me and to you"),
    work_h="Some things I’ve built", work_intro="Six live websites, for a sense of my style and the kind of businesses I’ve worked with.",
    work=["Architecture visualisation studio. Next.js, admin panel, hosting, backups.", "Vietnamese restaurant in New Zealand. WordPress.", "Interior design in Vietnam. WordPress.",
          "Accountants for small businesses in Australia. WordPress.", "Environmental and solar contractor in Da Nang. WordPress.", "Film production for hotels and resorts in Vietnam. WordPress."],
    end_h="Contact", end="Tell me what you’re running now and what worries you about it. I’ll tell you what I would do first.",
    dl=("Email", "Phone", "GitHub"))

VI = dict(
    lang="vi", base="../", title="Vu Le Thanh, quản trị hệ thống và lập trình",
    desc="Quản trị hệ thống và lập trình viên tự do tại Đà Nẵng. Máy chủ, code, bảo trì và bảo mật, một người lo trọn.",
    skip="Tới nội dung chính", nav=[("about", "giới thiệu"), ("skills", "kỹ năng"), ("how", "cách làm"), ("work", "sản phẩm"), ("contact", "liên hệ")],
    portrait="Chân dung Vu Le Thanh vẽ bằng ký tự",
    lead="Quản trị hệ thống, và cũng là người viết code. Tôi dựng máy chủ, làm ra thứ chạy trên đó, rồi ở lại chăm sóc cả hai.",
    sub="Bốn năm làm IT. Sống ở Đà Nẵng, làm việc với khách hàng trong và ngoài nước.",
    cta="Gửi email", about_h="Về tôi",
    about=["Tôi là quản trị hệ thống. Công việc hằng ngày là router, Wi-Fi, laptop, tài khoản, và những bảng theo dõi cho biết khi nào một trong số đó cần xử lý. Hiện tôi đang phát triển thêm theo hướng DevOps, bắt đầu từ AWS.",
           "Tôi cũng nhận dự án riêng: website, ứng dụng web và ứng dụng desktop. Làm cả hai khiến cách tôi xây sản phẩm khác đi. Tôi biết máy chủ chịu được đến đâu vì tự tay dựng nó, và biết ứng dụng cần gì vì chính tôi viết ra. Khi có sự cố, bạn không phải đoán nên gọi lập trình viên hay bên hosting.",
           "Tôi làm việc cùng công cụ AI và nói thẳng điều đó. AI giúp tôi nhanh hơn, nhưng không quyết định thứ gì được lên thật. Việc đó dựa vào kiểm thử, bản chạy thử và chính tôi mở trình duyệt ra xem."],
    skills_h="Những gì tôi phụ trách",
    skills=[("Máy chủ và hosting", "VPS Ubuntu, Docker, reverse proxy, cPanel, Cloudflare, DNS, HTTPS.", "Viết script đưa một VPS Ubuntu mới tinh đến lúc có tường lửa, tự cập nhật bảo mật và Docker chỉ bằng một lệnh."),
            ("Code", "Node.js, TypeScript, Python, Bash và SQL. Next.js và React cho web, WordPress, Electron cho ứng dụng Windows, MariaDB và Supabase cho dữ liệu.", "Viết lại website WordPress của một studio kiến trúc bằng Next.js, kèm trang quản trị để nhân viên tự đăng dự án."),
            ("AWS và DevOps, mức fresher", "GitHub Actions để chạy kiểm thử và build. Đang học EC2, S3, IAM, Lambda, Terraform và Ansible.", "Cập nhật một hàm Lambda viết bằng Python, chuyển dữ liệu giám sát thành báo cáo rồi lưu vào S3. Phần Terraform và Ansible do đồng nghiệp viết, và tôi đang học từ chính code đó."),
            ("Bảo mật", "Tường lửa, đăng nhập hai lớp, phân quyền, SPF, DKIM và DMARC cho email. Đang thử nghiệm Wazuh.", "Tìm ra khóa ký email trên DNS không còn khớp với máy chủ, lỗi có thể khiến email công ty rơi vào thư rác."),
            ("Giám sát", "Grafana, Prometheus, Loki, cảnh báo qua Telegram.", "Giảm nhịp tải của bảng theo dõi mạng 42 ô từ 5 giây xuống 1 phút một lần, vì chính việc giám sát đã trở thành gánh nặng."),
            ("Mạng văn phòng", "Router MikroTik, VLAN, VPN WireGuard, Wi-Fi UniFi.", "Truy lỗi chỉ laptop Windows mất internet trên một mạng, bắt đầu bằng việc loại trừ đường truyền và router."),
            ("Con người và thiết bị", "Google Workspace, quản lý máy Mac, cấp tài khoản và quyền truy cập.", "Hướng dẫn đồng nghiệp không rành kỹ thuật tự cài máy, từng màn hình một.")],
    how_h="Cách tôi làm việc",
    how=[("Bước rủi ro nào cũng có đường lui", "Khi chuyển LHBdesign khỏi WordPress, script để quay lại đã sẵn sàng trước khi chuyển. Nếu bản mới không qua được bước kiểm tra, bản cũ tự động trở lại."),
         ("Bạn xem trước, khách xem sau", "Mọi thay đổi lên địa chỉ chạy thử trước. Bạn xem và đồng ý thì mới lên thật."),
         ("Backup chỉ đáng tin khi đã khôi phục thử", "Bản sao được mã hóa và để ngoài máy chủ. Tôi thử cả bước khôi phục, không chỉ bước sao lưu."),
         ("Bạn nhận câu trả lời rõ ràng", "Việc gì xong, việc gì chưa, và tôi cần gì từ bạn. Điều gì chưa chắc, tôi nói là chưa chắc.")],
    plan_h="Nếu bạn giao máy chủ cho tôi",
    plan=[("Đầu tiên", "Tôi lập danh sách những gì bạn đang có: máy chủ, tên miền, chứng chỉ, tài khoản, và ai giữ mật khẩu nào. Tất cả vẫn đứng tên bạn."),
          ("Dựng", "Một VPS sạch, chỉ đăng nhập bằng khóa, chỉ mở cổng cần dùng, có Docker, HTTPS và tự cập nhật bảo mật."),
          ("Bảo vệ", "Backup hằng ngày ra ngoài máy chủ, một lần khôi phục thử, và cảnh báo khi web ngừng chạy, ổ đĩa đầy hoặc chứng chỉ sắp hết hạn."),
          ("Hằng tháng", "Cập nhật, kiểm tra backup, và một báo cáo ngắn về những gì đã thay đổi.")],
    dia_cap="Mô hình mẫu cho website của một doanh nghiệp. Đây là ví dụ, không phải hệ thống của khách hàng nào.",
    d=dict(v="khách truy cập", cf="Cloudflare", cf2="DNS, lọc", vps="VPS của bạn", fw="tường lửa", px="proxy HTTPS", app="website", db="dữ liệu", bk="backup", bk2="ở nơi khác", enc="hằng ngày, mã hóa", al="cảnh báo", al2="tới tôi và bạn"),
    work_h="Vài thứ tôi đã làm", work_intro="Sáu website đang chạy, để bạn hình dung phong cách của tôi và những doanh nghiệp tôi từng làm cùng.",
    work=["Studio diễn họa kiến trúc. Next.js, trang quản trị, hosting, backup.", "Nhà hàng Việt ở New Zealand. WordPress.", "Thiết kế nội thất tại Việt Nam. WordPress.",
          "Kế toán cho doanh nghiệp nhỏ ở Úc. WordPress.", "Nhà thầu môi trường và điện mặt trời tại Đà Nẵng. WordPress.", "Sản xuất phim cho khách sạn, resort tại Việt Nam. WordPress."],
    end_h="Liên hệ", end="Hãy kể tôi nghe bạn đang chạy những gì và lo nhất điều gì. Tôi sẽ nói việc mình sẽ làm đầu tiên.",
    dl=("Email", "Điện thoại", "GitHub"))


def dia_text(d):
    """Boxes are padded from the text, so both languages line up."""
    W1, W2 = 18, 53
    c = lambda s, w, t=None: " " * ((w - len(s)) // 2) + (f"<{t}>{s}</{t}>" if t else s) + " " * (w - len(s) - (w - len(s)) // 2)
    bar = lambda w: "─" * w
    L = []
    L.append(c(d["v"], W1 + 2))
    L.append(c("│", W1 + 2))
    L.append(c("▼", W1 + 2) + "     ┌─ <b>" + d["vps"] + "</b> " + bar(W2 - len(d["vps"]) - 3) + "┐")
    f, p, w = 13, 13, 11                              # inner widths: firewall, proxy, website / database
    pad = W2 - (2 + f + 2 + 3 + p + 2 + 3 + w + 2)    # what is left on the right
    r = " " * pad
    L.append("┌" + bar(W1) + "┐     │  ┌" + bar(f) + "┐   ┌" + bar(p) + "┐   ┌" + bar(w) + "┐" + r + "│")
    L.append("│" + c(d["cf"], W1, "b") + "├────▶│  │" + c(d["fw"], f, "b") + "├──▶│" + c(d["px"], p, "b") + "├──▶│" + c(d["app"], w, "b") + "│" + r + "│")
    L.append("│" + c(d["cf2"], W1) + "│     │  └" + bar(f) + "┘   └" + bar(p) + "┘   └" + bar(w // 2) + "┬" + bar(w - w // 2 - 1) + "┘" + r + "│")
    L.append("└" + bar(W1) + "┘     │" + " " * (2 + f + 2 + 3 + p + 2 + 3) + "┌" + bar(w // 2) + "▼" + bar(w - w // 2 - 1) + "┐" + r + "│")
    mid = 2 + f + 2 + 3 + p + 2 + 3
    L.append(" " * (W1 + 7) + "│" + " " * mid + "│" + c(d["db"], w, "b") + "│" + r + "│")
    L.append(" " * (W1 + 7) + "│" + " " * mid + "└" + bar(w // 2) + "┬" + bar(w - w // 2 - 1) + "┘" + r + "│")
    x1, x2 = 10, mid + 1 + w // 2                      # columns where alerts and backups leave the VPS box
    L.append(" " * (W1 + 7) + "└" + bar(x1) + "┬" + bar(x2 - x1 - 1) + "┼" + bar(W2 - x2 - 1) + "┘")
    off = W1 + 8
    def two(s1, s2, t1=None, t2=None):
        a0, b0 = off + x1 - len(s1) // 2, off + x2 - len(s2) // 2
        g = lambda s, t: f"<{t}>{s}</{t}>" if t else s
        return " " * a0 + g(s1, t1) + " " * (b0 - a0 - len(s1)) + g(s2, t2)
    L.append(two("│", d["enc"], None, "i"))
    L.append(two("▼", "▼"))
    L.append(two(d["al"], d["bk"], "b", "b"))
    L.append(two(d["al2"], d["bk2"]))
    return "\n".join(s.rstrip() for s in L)


def dia_narrow(d):
    """The same setup, stacked for phones."""
    w = 26
    c = lambda s, t=None: " " * ((w - len(s)) // 2) + (f"<{t}>{s}</{t}>" if t else s) + " " * (w - len(s) - (w - len(s)) // 2)
    row = lambda s, t=None: "│" + c(s, t) + "│"
    m = w // 2
    L = [" " + c(d["v"]), " " + c("▼"), "┌" + "─" * w + "┐", row(d["cf"], "b"), row(d["cf2"]), "└" + "─" * (m - 1) + "┬" + "─" * (w - m) + "┘", " " + c("▼"),
         "┌─ <b>" + d["vps"] + "</b> " + "─" * (w - len(d["vps"]) - 3) + "┐"]
    for i, k in enumerate(("fw", "px", "app", "db")):
        L += ([row("▼")] if i else []) + [row(d[k], "b")]
    L += ["└" + "─" * (m - 1) + "┬" + "─" * (w - m) + "┘", " " + c(d["enc"], "i"), " " + c("▼"), " " + c(d["bk"], "b"), " " + c(d["bk2"]), "", " " + c(d["al"], "b"), " " + c(d["al2"])]
    return "\n".join(x.rstrip() for x in L)


def page(t):
    e = escape
    b = t["base"]
    url = "https://thanhvu8520.github.io/" + ("vi/" if t["lang"] == "vi" else "")
    en_href, vi_href = ("../", "./") if t["lang"] == "vi" else ("./", "vi/")
    cur = lambda l: ' aria-current="page"' if l == t["lang"] else ""
    return f"""<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['desc'])}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="https://thanhvu8520.github.io/">
<link rel="alternate" hreflang="vi" href="https://thanhvu8520.github.io/vi/">
<meta property="og:type" content="profile"><meta property="og:url" content="{url}">
<meta property="og:title" content="{e(t['title'])}"><meta property="og:description" content="{e(t['desc'])}">
<meta property="og:image" content="https://thanhvu8520.github.io/img/og.png"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0f1512">
<link rel="icon" href="{b}img/icon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600&amp;family=JetBrains+Mono:wght@400;500&amp;display=swap">
<link rel="stylesheet" href="{b}style.css">
</head>
<body>
<a class="skip" href="#about">{e(t['skip'])}</a>
<header class="wrap">
<nav><ul>{''.join(f'<li><a href="#{i}">{e(n)}</a></li>' for i, n in t['nav'])}</ul>
<div class="langs"><a href="{en_href}" lang="en" hreflang="en" title="English"{cur('en')}>EN</a><a href="{vi_href}" lang="vi" hreflang="vi" title="Tiếng Việt"{cur('vi')}>VI</a></div></nav>
<div class="hero">
<div><h1>Vu Le Thanh</h1>
<p class="lead">{e(t['lead'])}</p>
<p class="sub">{e(t['sub'])}</p>
<p class="act"><a class="btn" href="mailto:{MAIL}">{e(t['cta'])}</a><a href="tel:{TEL}">{TEL_SHOWN}</a></p></div>
<div class="portrait" role="img" aria-label="{e(t['portrait'])}">{PORTRAIT}</div>
</div>
</header>
<main>
<section id="about"><div class="wrap"><h2>{e(t['about_h'])}</h2><div class="about">{''.join(f'<p>{e(p)}</p>' for p in t['about'])}</div></div></section>
<section id="skills"><div class="wrap"><h2>{e(t['skills_h'])}</h2><div><div class="layers">
{''.join(f'<div class="layer"><div><h3>{e(h)}</h3><p class="muted">{e(s)}</p></div><p>{e(x)}</p></div>' for h, s, x in t['skills'])}
</div></div></div></section>
<section id="how"><div class="wrap"><h2>{e(t['how_h'])}</h2><div class="rules">
{''.join(f'<div><h3>{e(h)}</h3><p>{e(x)}</p></div>' for h, x in t['how'])}
</div></div></section>
<section id="plan"><div class="wrap"><h2>{e(t['plan_h'])}</h2><div><ol class="plan">
{''.join(f'<li><b>{e(h)}</b><span>{e(x)}</span></li>' for h, x in t['plan'])}
</ol><figure><figcaption>{e(t['dia_cap'])}</figcaption><pre class="dia wide" tabindex="0">{dia_text(t['d'])}</pre><pre class="dia narrow">{dia_narrow(t['d'])}</pre></figure></div></div></section>
<section id="work"><div class="wrap"><h2>{e(t['work_h'])}</h2><div><p class="intro muted">{e(t['work_intro'])}</p><div class="work">
{''.join(f'<a href="{u}" target="_blank" rel="noopener"><img src="{b}img/{k}.jpg" alt="" width="720" height="450" loading="lazy"><h3>{e(n)}</h3><p>{e(x)}</p></a>' for (k, n, u), x in zip(SITES, t['work']))}
</div></div></div></section>
<section id="contact" class="end"><div class="wrap"><h2>{e(t['end_h'])}</h2><div><p class="big">{e(t['end'])}</p>
<dl><dt>{t['dl'][0]}</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd><dt>{t['dl'][1]}</dt><dd><a href="tel:{TEL}">{TEL_SHOWN}</a></dd><dt>{t['dl'][2]}</dt><dd><a href="https://github.com/thanhvu8520">thanhvu8520</a></dd></dl></div></div></section>
</main>
</body>
</html>
"""


(ROOT / "index.html").write_text(page(EN))
(ROOT / "vi").mkdir(exist_ok=True)
(ROOT / "vi/index.html").write_text(page(VI))
print("built index.html and vi/index.html")

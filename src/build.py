#!/usr/bin/env python3
"""Builds index.html (English) and vi/index.html (Vietnamese). Edit the text below, then run: python3 src/build.py"""
from hashlib import md5
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSS = md5((ROOT / "style.css").read_bytes()).hexdigest()[:8]    # so browsers fetch the new styles after a change
MAIL, TEL, TEL_SHOWN = "thanhvu8520@gmail.com", "+84359810198", "+84 35 981 0198"

SITES = [("lhb", "LHBdesign", "https://lhbdesign.studio/"), ("saigon60s", "Saigon ’60s", "https://saigon60s.co.nz/"),
         ("laccorner", "Lạc Corner", "https://laccorner.com/"), ("taxationhouse", "Taxation House", "https://taxationhouse.com.au/"),
         ("promax", "ProMax Group", "https://promaxgroup.com.vn/"), ("ava", "AVA Agency", "https://avaagency.vn/")]

EN = dict(
    lang="en", base="", title="Vu Le Thanh, system administrator and developer",
    desc="System administrator and freelance developer in Da Nang, Vietnam. Servers, code, maintenance and security, handled by one person.",
    skip="Skip to content", menu="menu", theme=("Switch to ", "light", "dark"), nav=[("about", "about"), ("experience", "experience"), ("skills", "skills"), ("uiux", "UI/UX"), ("model", "sample setup"), ("work", "work"), ("contact", "contact")],
    lead="System administrator who also writes the code. I set up the server, build what runs on it, and stay to look after both.",
    sub="Four years in IT. Based in Da Nang, Vietnam, working with clients in Vietnam and abroad.",
    cta="Email me", about_h="About me",
    about=["I work as a system administrator. My days are routers, Wi-Fi, laptops, accounts, and the dashboards that tell me when one of them needs attention. I’m now growing into DevOps, starting with AWS.",
           "I also take on freelance work: websites, web apps and desktop apps. Doing both changes how I build. I know what the server can take because I set it up, and I know what the app needs because I wrote it. When something breaks, you don’t have to work out whether to call the developer or the hosting person.",
           "I build with AI coding tools and I’m open about that. They make me faster. They don’t decide what goes live: tests, a staging copy and my own check in the browser do."],
    exp_h="Experience",
    exp_intro="Four years in IT. Today I do two jobs side by side.",
    exp=[("System administrator", "Software company, full-time",
          [("Network and internet lines", "Run an office network with a pair of routers that cover for each other, several internet lines, a separate VLAN for each group, and VPN for remote staff."),
           ("Security policy", "Bring browser security settings based on the CIS benchmark to staff laptops: research, a small test group, then the wider rollout."),
           ("Accounts and access", "Give new staff the access their role needs, take it back when they leave or change project, and manage Macs remotely."),
           ("Monitoring and incidents", "Watch the network and servers in Grafana, with alerts to Telegram. When something breaks, use the data to find the cause, not only restart it."),
           ("Planned changes", "Before a firewall change or a system move, write down the risk, the before and after, how to test it and how to undo it."),
           ("Evaluating tools", "Testing Wazuh for security monitoring, and listing its upkeep, backup and restore work before recommending it."),
           ("Asset management", "Wrote the device inventory in the company’s internal system: staff confirm what they hold, and IT sees who hasn’t answered and reminds them."),
           ("Reporting to managers", "Write short reports in plain words: the problem, the options and what I recommend.")]),
         ("Freelance developer", "Clients in Vietnam, Australia and New Zealand",
          [("Websites", "WordPress sites for a restaurant, an accounting firm, an interior designer, a contractor and a film producer."),
           ("Moving systems", "Moved LHBdesign from WordPress to Next.js, with its hosting and backups."),
           ("Desktop app", "Runs on Windows, with automatic tests and builds.")])],
    ux_h="UI/UX", ux_intro="I design for the person who has to use the screen every day, often someone who isn’t technical.",
    ux=[("Drafts before code", "I draw the screens first and compare several directions. For one desktop app I made six before building any of them."),
        ("Forms that explain themselves", "On a company’s internal system I added help notes and marked the required fields on leave, overtime, equipment and repair requests."),
        ("One interface, every situation", "Phone and desktop, light and dark, Vietnamese and English. Loading, empty and error screens are designed too."),
        ("Readable and reachable", "I check text contrast, button size and keyboard use in a real browser, not by eye.")],
    skills_h="What I look after",
    skills=[("Servers and hosting", "Ubuntu VPS, Docker, reverse proxies, cPanel, Cloudflare, DNS, HTTPS.", "Wrote a setup script that takes a fresh Ubuntu VPS to firewall, automatic security updates and Docker in one command."),
            ("Code", "Node.js, TypeScript, Python, Bash and SQL. Next.js and React for the web, WordPress, Electron for Windows apps, MariaDB and Supabase for data.", "Rebuilt an architecture studio’s WordPress site in Next.js, with an admin panel its staff use to publish projects."),
            ("Security", "Firewalls, two-factor sign-in, access rights, SPF, DKIM and DMARC for email. Testing Wazuh.", "Found a mail-signing key in DNS that no longer matched the server, a fault that can send a company’s email to spam."),
            ("Monitoring", "Grafana, Prometheus, Loki, alerts to Telegram.", "Slowed a 42-panel network dashboard from a refresh every 5 seconds to every minute, because the monitoring itself had become the load."),
            ("Office network", "MikroTik routers, VLANs, WireGuard VPN, UniFi Wi-Fi.", "Tracked a fault where only Windows laptops lost internet on one network, ruling out the line and the router first."),
            ("People and devices", "Google Workspace, Mac device management, new accounts and access.", "Walked colleagues who aren’t technical through enrolling their own laptop, one screen at a time."),
            ("AWS and DevOps, junior level", "GitHub Actions for tests and builds. Learning EC2, S3, IAM, Lambda, Terraform and Ansible.", "Updated a Python Lambda that turns monitoring data into a report and saves it to S3. A colleague wrote the Terraform and Ansible around it, and I’m learning from that code.")],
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
    model_h="A sample setup for a business website",
    model_intro="This is what I would propose for a company that depends on its website. It is an example, not a client’s system.",
    d=dict(alt="Visitors pass through Cloudflare to the live server, which holds the HTTPS proxy, the website and the database. New code is tested, goes to a staging copy, and reaches the live server after the client approves. The live server sends backups to another provider and is monitored.",
           v=("Visitors", ["phone, computer"]), cf=("Cloudflare", ["DNS, caching,", "blocks bad traffic"]), live="Live server", live2="key-only sign-in, web ports only",
           px=("HTTPS proxy", ["certificates"]), app=("Website", ["in Docker"]), db=("Database", ["not public"]), bk=("Backups", ["daily, encrypted,", "another provider"]),
           git=("New code", ["on GitHub"]), ci=("Tests, build", ["run by themselves"]), st=("Staging copy", ["same setup, private address"]), ok="you approve", short=["alerts to me", "and to you"], mon=("Monitoring", ["downtime, disk, certificate:", "alerts to me and to you"])),
    model=[("Bad traffic meets a filter first", "Cloudflare filters traffic and serves images from a location near the visitor."),
           ("One clean server", "Each part runs separately, so updating the website doesn’t touch the database."),
           ("Customer data stays inside", "The database can’t be reached from the internet, only from the website."),
           ("No surprises on the live site", "Every change is tested and shown to you first. If a release fails its check, the old one comes back."),
           ("The data outlives the server", "Backups sit with another provider, and I test restoring them."),
           ("Problems are noticed early", "Alerts cover downtime, a full disk and a certificate about to expire.")],
    work_h="Some things I’ve built", work_intro="Six live websites, for a sense of my style and the kind of businesses I’ve worked with. On the WordPress sites I did all of it: design, build, hosting and maintenance.",
    work=["Architecture visualisation studio. Next.js, admin panel, hosting, backups.", "Vietnamese restaurant in New Zealand. WordPress.", "Interior design in Vietnam. WordPress.",
          "Accountants for small businesses in Australia. WordPress.", "Environmental and solar contractor in Da Nang. WordPress.", "Film production for hotels and resorts in Vietnam. WordPress."],
    end_h="Contact", end="Tell me what you’re running now and what worries you about it. I’ll tell you what I would do first.",
    dl=("Email", "Phone", "GitHub"))

VI = dict(
    lang="vi", base="../", title="Vu Le Thanh, quản trị hệ thống và lập trình",
    desc="Quản trị hệ thống và lập trình viên tự do tại Đà Nẵng. Máy chủ, code, bảo trì và bảo mật, một người lo trọn.",
    skip="Tới nội dung chính", menu="menu", theme=("Chuyển sang nền ", "sáng", "tối"), nav=[("about", "giới thiệu"), ("experience", "kinh nghiệm"), ("skills", "kỹ năng"), ("uiux", "UI/UX"), ("model", "mô hình mẫu"), ("work", "sản phẩm"), ("contact", "liên hệ")],
    lead="Quản trị hệ thống, và cũng là người viết code. Tôi dựng máy chủ, làm ra thứ chạy trên đó, rồi ở lại chăm sóc cả hai.",
    sub="Bốn năm làm IT. Sống ở Đà Nẵng, làm việc với khách hàng trong và ngoài nước.",
    cta="Gửi email", about_h="Về tôi",
    about=["Tôi là quản trị hệ thống. Công việc hằng ngày là router, Wi-Fi, laptop, tài khoản, và những bảng theo dõi cho biết khi nào một trong số đó cần xử lý. Hiện tôi đang phát triển thêm theo hướng DevOps, bắt đầu từ AWS.",
           "Tôi cũng nhận dự án riêng: website, ứng dụng web và ứng dụng desktop. Làm cả hai khiến cách tôi xây sản phẩm khác đi. Tôi biết máy chủ chịu được đến đâu vì tự tay dựng nó, và biết ứng dụng cần gì vì chính tôi viết ra. Khi có sự cố, bạn không phải đoán nên gọi lập trình viên hay bên hosting.",
           "Tôi làm việc cùng công cụ AI và nói thẳng điều đó. AI giúp tôi nhanh hơn, nhưng không quyết định thứ gì được lên thật. Việc đó dựa vào kiểm thử, bản chạy thử và chính tôi mở trình duyệt ra xem."],
    exp_h="Kinh nghiệm",
    exp_intro="Bốn năm làm IT. Hiện tôi làm song song hai vai trò.",
    exp=[("Quản trị hệ thống", "Công ty phần mềm, toàn thời gian",
          [("Mạng và đường truyền", "Vận hành mạng văn phòng với cặp router dự phòng cho nhau, nhiều đường internet, VLAN riêng cho từng nhóm và VPN cho người làm từ xa."),
           ("Chính sách bảo mật", "Đưa cấu hình bảo mật trình duyệt theo chuẩn CIS vào máy nhân viên: nghiên cứu, thử trên nhóm nhỏ, rồi triển khai rộng hơn."),
           ("Tài khoản và quyền truy cập", "Cấp quyền theo đúng vai trò cho người mới, thu hồi khi họ nghỉ việc hoặc chuyển dự án, và quản lý máy Mac từ xa."),
           ("Giám sát và xử lý sự cố", "Theo dõi mạng và máy chủ bằng Grafana, cảnh báo về Telegram. Khi có sự cố, dùng số liệu để tìm nguyên nhân, không chỉ khởi động lại."),
           ("Thay đổi có kế hoạch", "Trước khi sửa firewall hay chuyển hệ thống, viết rõ rủi ro, trước và sau khác gì, cách kiểm tra và cách quay lại."),
           ("Đánh giá công cụ mới", "Đang thử nghiệm Wazuh để giám sát bảo mật, liệt kê việc bảo trì, sao lưu và khôi phục trước khi đề xuất dùng."),
           ("Quản lý tài sản", "Viết phần kiểm kê thiết bị cho hệ thống nội bộ: nhân viên tự xác nhận máy mình đang giữ, IT thấy ai chưa trả lời và gửi nhắc."),
           ("Báo cáo cho quản lý", "Viết báo cáo ngắn bằng lời dễ hiểu: vấn đề là gì, có những phương án nào và tôi đề xuất gì.")]),
         ("Lập trình viên tự do", "Khách hàng ở Việt Nam, Úc và New Zealand",
          [("Website", "WordPress cho nhà hàng, công ty kế toán, đơn vị nội thất, nhà thầu và đơn vị làm phim."),
           ("Chuyển hệ thống", "Chuyển LHBdesign từ WordPress sang Next.js, lo cả hosting và backup."),
           ("Ứng dụng desktop", "Chạy trên Windows, có kiểm thử và build tự động.")])],
    ux_h="UI/UX", ux_intro="Tôi thiết kế cho người phải dùng màn hình đó mỗi ngày, thường là người không rành kỹ thuật.",
    ux=[("Vẽ trước, code sau", "Tôi dựng màn hình mẫu và so sánh vài hướng trước. Với một ứng dụng desktop, tôi làm sáu hướng rồi mới bắt đầu xây."),
        ("Biểu mẫu tự giải thích", "Trên hệ thống nội bộ của một công ty, tôi thêm chú thích và đánh dấu ô bắt buộc cho đơn nghỉ phép, tăng ca, xin thiết bị và sửa chữa."),
        ("Một giao diện, đủ tình huống", "Điện thoại và máy tính, nền sáng và tối, tiếng Việt và tiếng Anh. Màn hình đang tải, trống và báo lỗi cũng được thiết kế."),
        ("Dễ đọc, dễ bấm", "Tôi kiểm tra độ tương phản, cỡ nút và thao tác bàn phím trên trình duyệt thật, không ước lượng bằng mắt.")],
    skills_h="Những gì tôi phụ trách",
    skills=[("Máy chủ và hosting", "VPS Ubuntu, Docker, reverse proxy, cPanel, Cloudflare, DNS, HTTPS.", "Viết script đưa một VPS Ubuntu mới tinh đến lúc có tường lửa, tự cập nhật bảo mật và Docker chỉ bằng một lệnh."),
            ("Code", "Node.js, TypeScript, Python, Bash và SQL. Next.js và React cho web, WordPress, Electron cho ứng dụng Windows, MariaDB và Supabase cho dữ liệu.", "Viết lại website WordPress của một studio kiến trúc bằng Next.js, kèm trang quản trị để nhân viên tự đăng dự án."),
            ("Bảo mật", "Tường lửa, đăng nhập hai lớp, phân quyền, SPF, DKIM và DMARC cho email. Đang thử nghiệm Wazuh.", "Tìm ra khóa ký email trên DNS không còn khớp với máy chủ, lỗi có thể khiến email công ty rơi vào thư rác."),
            ("Giám sát", "Grafana, Prometheus, Loki, cảnh báo qua Telegram.", "Giảm nhịp tải của bảng theo dõi mạng 42 ô từ 5 giây xuống 1 phút một lần, vì chính việc giám sát đã trở thành gánh nặng."),
            ("Mạng văn phòng", "Router MikroTik, VLAN, VPN WireGuard, Wi-Fi UniFi.", "Truy lỗi chỉ laptop Windows mất internet trên một mạng, bắt đầu bằng việc loại trừ đường truyền và router."),
            ("Con người và thiết bị", "Google Workspace, quản lý máy Mac, cấp tài khoản và quyền truy cập.", "Hướng dẫn đồng nghiệp không rành kỹ thuật tự cài máy, từng màn hình một."),
            ("AWS và DevOps, mức fresher", "GitHub Actions để chạy kiểm thử và build. Đang học EC2, S3, IAM, Lambda, Terraform và Ansible.", "Cập nhật một hàm Lambda viết bằng Python, chuyển dữ liệu giám sát thành báo cáo rồi lưu vào S3. Phần Terraform và Ansible do đồng nghiệp viết, và tôi đang học từ chính code đó.")],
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
    model_h="Mô hình mẫu cho website doanh nghiệp",
    model_intro="Cách tôi sẽ đề xuất cho một công ty sống nhờ website. Đây là ví dụ, không phải hệ thống của khách hàng nào.",
    d=dict(alt="Khách truy cập đi qua Cloudflare tới máy chủ chính, nơi có proxy HTTPS, website và cơ sở dữ liệu. Code mới được kiểm thử, lên bản chạy thử, và chỉ lên máy chủ chính khi khách hàng duyệt. Máy chủ chính gửi backup sang nhà cung cấp khác và được giám sát.",
           v=("Khách truy cập", ["điện thoại, máy tính"]), cf=("Cloudflare", ["DNS, bộ nhớ đệm,", "chặn truy cập xấu"]), live="Máy chủ chính", live2="đăng nhập bằng khóa, chỉ mở cổng web",
           px=("Proxy HTTPS", ["chứng chỉ"]), app=("Website", ["trong Docker"]), db=("Dữ liệu", ["chỉ nội bộ"]), bk=("Backup", ["hằng ngày, mã hóa,", "nhà cung cấp khác"]),
           git=("Code mới", ["trên GitHub"]), ci=("Kiểm thử, build", ["chạy tự động"]), st=("Bản chạy thử", ["cấu hình giống hệt, địa chỉ riêng"]), ok="bạn duyệt", short=["báo cho tôi", "và bạn"], mon=("Giám sát", ["web, ổ đĩa, chứng chỉ:", "báo cho tôi và bạn"])),
    model=[("Truy cập xấu dừng ở vòng ngoài", "Cloudflare lọc truy cập và gửi hình ảnh từ nơi gần khách nhất."),
           ("Một máy chủ gọn gàng", "Mỗi phần chạy riêng, nên cập nhật website không đụng tới dữ liệu."),
           ("Dữ liệu khách hàng nằm bên trong", "Cơ sở dữ liệu không mở ra internet, chỉ website kết nối được."),
           ("Web thật không có bất ngờ", "Mọi thay đổi được kiểm thử và bạn xem trước. Bản mới không qua được bước kiểm tra thì bản cũ tự trở lại."),
           ("Hỏng máy chủ, vẫn còn dữ liệu", "Backup nằm ở nhà cung cấp khác, và tôi có thử khôi phục."),
           ("Có chuyện là biết sớm", "Cảnh báo khi web ngừng chạy, ổ đĩa đầy hoặc chứng chỉ sắp hết hạn.")],
    work_h="Vài thứ tôi đã làm", work_intro="Sáu website đang chạy, để bạn hình dung phong cách của tôi và những doanh nghiệp tôi từng làm cùng. Các website WordPress do tôi làm trọn: thiết kế, dựng trang, hosting và bảo trì.",
    work=["Studio diễn họa kiến trúc. Next.js, trang quản trị, hosting, backup.", "Nhà hàng Việt ở New Zealand. WordPress.", "Thiết kế nội thất tại Việt Nam. WordPress.",
          "Kế toán cho doanh nghiệp nhỏ ở Úc. WordPress.", "Nhà thầu môi trường và điện mặt trời tại Đà Nẵng. WordPress.", "Sản xuất phim cho khách sạn, resort tại Việt Nam. WordPress."],
    end_h="Liên hệ", end="Hãy kể tôi nghe bạn đang chạy những gì và lo nhất điều gì. Tôi sẽ nói việc mình sẽ làm đầu tiên.",
    dl=("Email", "Điện thoại", "GitHub"))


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


def page(t):
    e = escape
    b = t["base"]
    url = "https://thanhvu8520.github.io/" + ("vi/" if t["lang"] == "vi" else "")
    en_href, vi_href = ("../", "./") if t["lang"] == "vi" else ("./", "vi/")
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
<link rel="alternate" hreflang="en" href="https://thanhvu8520.github.io/">
<link rel="alternate" hreflang="vi" href="https://thanhvu8520.github.io/vi/">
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
<a class="skip" href="#about">{e(t['skip'])}</a>
<header class="wrap">
<nav><details class="menu"><summary>{e(t['menu'])}</summary><ul>{links}</ul></details><ul class="bar">{links}</ul>
<div class="langs"><button class="theme" type="button" hidden>{SUN}{MOON}<span class="sr">{e(t["theme"][0])}<span class="to-light">{e(t["theme"][1])}</span><span class="to-dark">{e(t["theme"][2])}</span></span></button><a href="{en_href}" lang="en" hreflang="en" title="English"{cur('en')}>EN</a><a href="{vi_href}" lang="vi" hreflang="vi" title="Tiếng Việt"{cur('vi')}>VI</a></div></nav>
<div class="hero">
<div><h1>Vu Le Thanh</h1>
<p class="lead">{e(t['lead'])}</p>
<p class="sub">{e(t['sub'])}</p>
<p class="act"><a class="btn" href="mailto:{MAIL}">{e(t['cta'])}</a><a href="tel:{TEL}">{TEL_SHOWN}</a></p></div>
</div>
</header>
<main>
<section id="about"><div class="wrap"><h2>{e(t['about_h'])}</h2><div class="about">{''.join(f'<p>{e(p)}</p>' for p in t['about'])}</div></div></section>
<section id="experience"><div class="wrap"><h2>{e(t['exp_h'])}</h2><div><p class="intro lead2">{e(t['exp_intro'])}</p><div class="layers exp">
{''.join(f'<div class="layer"><div><h3>{e(n)}</h3><p class="muted">{e(o)}</p></div><ul>{"".join(f"<li><b>{e(h)}</b>{e(x)}</li>" for h, x in xs)}</ul></div>' for n, o, xs in t['exp'])}
</div></div></div></section>
<section id="skills"><div class="wrap"><h2>{e(t['skills_h'])}</h2><div><div class="layers">
{''.join(f'<div class="layer"><div><h3>{e(h)}</h3><p class="muted">{e(s)}</p></div><p>{e(x)}</p></div>' for h, s, x in t['skills'])}
</div></div></div></section>
<section id="uiux"><div class="wrap"><h2>{e(t['ux_h'])}</h2><div><p class="intro lead2">{e(t['ux_intro'])}</p><div class="rules">
{''.join(f'<div><h3>{e(h)}</h3><p>{e(x)}</p></div>' for h, x in t['ux'])}
</div></div></div></section>
<section id="how"><div class="wrap"><h2>{e(t['how_h'])}</h2><div class="rules">
{''.join(f'<div><h3>{e(h)}</h3><p>{e(x)}</p></div>' for h, x in t['how'])}
</div></div></section>
<section id="plan"><div class="wrap"><h2>{e(t['plan_h'])}</h2><div><ol class="plan">
{''.join(f'<li><b>{e(h)}</b><span>{e(x)}</span></li>' for h, x in t['plan'])}
</ol></div></div></section>
<section id="model"><div class="wrap"><h2>{e(t['model_h'])}</h2><p class="intro lead2">{e(t['model_intro'])}</p>
<figure class="full">{wide(t['d'])}{narrow(t['d'])}</figure>
<ol class="legend full">{''.join(f'<li><h3>{e(h)}</h3><p>{e(x)}</p></li>' for h, x in t['model'])}</ol></div></section>
<section id="work"><div class="wrap"><h2>{e(t['work_h'])}</h2><div><p class="intro muted">{e(t['work_intro'])}</p><div class="work">
{''.join(f'<a href="{u}" target="_blank" rel="noopener"><img src="{b}img/{k}.jpg" alt="" width="720" height="450" loading="lazy"><h3>{e(n)}</h3><p>{e(x)}</p></a>' for (k, n, u), x in zip(SITES, t['work']))}
</div></div></div></section>
<section id="contact" class="end"><div class="wrap"><h2>{e(t['end_h'])}</h2><div><p class="big">{e(t['end'])}</p>
<dl><dt>{t['dl'][0]}</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd><dt>{t['dl'][1]}</dt><dd><a href="tel:{TEL}">{TEL_SHOWN}</a></dd><dt>{t['dl'][2]}</dt><dd><a href="https://github.com/thanhvu8520">thanhvu8520</a></dd></dl></div></div></section>
</main>
<script>
const root=document.documentElement,btn=document.querySelector(".theme");const tip=()=>btn.title=btn.innerText.trim();btn.hidden=false;tip();
btn.addEventListener("click",()=>{{const t=root.dataset.theme=="light"?"dark":"light";root.dataset.theme=t;document.querySelector("[name=theme-color]").content=t=="light"?"#f4f6f2":"#0f1512";tip();try{{localStorage.theme=t}}catch(e){{}}}});
document.querySelectorAll(".menu a").forEach(a=>a.addEventListener("click",()=>a.closest("details").open=false))</script>
</body>
</html>
"""


(ROOT / "index.html").write_text(page(EN))
(ROOT / "vi").mkdir(exist_ok=True)
(ROOT / "vi/index.html").write_text(page(VI))
print("built index.html and vi/index.html")

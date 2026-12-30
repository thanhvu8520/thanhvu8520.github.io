"""The sample setups shown after the first one: text in both languages, and one wide and one narrow drawing each."""

EN = [
    dict(tab="Always on", when="For when an hour offline means lost orders.",
         alt="Visitors pass through Cloudflare, which shares them between two identical web servers. Both use one main database, which is copied continuously to a standby. Backups are taken from the standby, and everything is monitored.",
         v=("Visitors", ["phone, computer"]), cf=("Cloudflare", ["shares the traffic,", "skips a failed server"]),
         a=("Web server A", ["website in Docker"]), b=("Web server B", ["same as server A"]),
         db=("Main database", ["not public"]), rep=("Standby copy", ["updated all the time"]), copy="copies",
         bk=("Backups", ["daily, encrypted,", "another provider"]), mon=("Monitoring", ["alerts to me", "and to you"]),
         legend=["If one server fails, visitors go to the other.", "Servers are updated one at a time, so the site stays up.", "The database only accepts the two web servers.",
                 "The standby takes over if the main database fails.", "Backups come from the standby and don’t slow the site.", "Alerts as soon as one part stops."]),
    dict(tab="On AWS", when="For traffic that rises and falls, or a company already on AWS.",
         alt="Visitors pass through Cloudflare into your AWS account, to a load balancer, web servers on EC2 and a private RDS database. Backups and images go to S3, and CloudWatch watches the system and the cost. New code is tested in GitHub Actions and goes live after you approve.",
         v=("Visitors", ["phone, computer"]), cf=("Cloudflare", ["DNS, blocks", "bad traffic"]), acc="Your AWS account", acc2="separate rights for each person (IAM)",
         lb=("Load balancer", ["ALB, HTTPS"]), ec=("Web servers", ["EC2, more when", "it gets busy"]), db=("Database", ["RDS, private network"]), s3=("Storage", ["S3, images and", "locked backups"]),
         mon=("Monitoring", ["CloudWatch,", "faults and cost"]), git=("New code", ["GitHub Actions,", "tests, build"]), ok="you approve",
         legend=["Bad traffic is filtered before it reaches AWS.", "The account is yours, and each person has their own rights.", "Servers are added when it’s busy and removed when it’s quiet.",
                 "The database sits in a private network.", "Backups are locked, so nobody can delete them early.", "Alerts for faults, and when the cost passes your limit."]),
    dict(tab="Office network", when="For a company with people in the office and working remotely.",
         alt="Two internet lines and a VPN for remote staff reach a pair of routers with a firewall. Behind them, staff, internal servers and guest Wi-Fi are on separate networks. Monitoring sends alerts to Telegram.",
         i1=("Internet 1", ["main line"]), i2=("Internet 2", ["takes over if", "line 1 fails"]), i2s=("Internet 2", ["takes over"]), rem=("Remote staff", ["through the VPN"]),
         rt="Routers, firewall", rt2="cover for each other", ra=("Router A", ["running"]), rb=("Router B", ["ready"]),
         st=("Staff", ["own network,", "two-factor sign-in"]), srv=("Internal servers", ["only for people", "who need them"]), gu=("Guest Wi-Fi", ["internet only"]),
         mon=("Monitoring", ["lines and routers,", "alerts to Telegram"]),
         legend=["If one line fails, the other takes over.", "Two routers cover for each other, and the firewall blocks by default.", "Remote staff get in only through the VPN.",
                 "Rights by role, taken back when someone leaves.", "Guests can’t see the internal network.", "Alerts when a line or a router has a problem."]),
]

VI = [
    dict(tab="Chạy liên tục", when="Khi web ngừng một giờ là mất đơn hàng.",
         alt="Khách truy cập đi qua Cloudflare, được chia cho hai máy chủ web giống hệt nhau. Cả hai dùng chung một database chính, database này được sao chép liên tục sang bản dự phòng. Backup lấy từ bản dự phòng, và toàn bộ được giám sát.",
         v=("Khách truy cập", ["điện thoại, máy tính"]), cf=("Cloudflare", ["chia tải, bỏ qua", "máy đang hỏng"]),
         a=("Máy chủ web A", ["website chạy", "trong Docker"]), b=("Máy chủ web B", ["giống hệt máy A"]),
         db=("Database chính", ["chỉ nội bộ"]), rep=("Bản dự phòng", ["cập nhật liên tục"]), copy="sao chép",
         bk=("Backup", ["hằng ngày, mã hóa,", "nhà cung cấp khác"]), mon=("Giám sát", ["báo cho tôi", "và bạn"]),
         legend=["Một máy hỏng, khách được chuyển sang máy còn lại.", "Cập nhật từng máy một, web không phải ngừng.", "Database chỉ nhận kết nối từ hai máy chủ web.",
                 "Bản dự phòng thay thế khi database chính hỏng.", "Backup lấy từ bản dự phòng, không làm chậm web.", "Báo ngay khi một phần ngừng chạy."]),
    dict(tab="Trên AWS", when="Khi lượng khách lên xuống nhiều, hoặc công ty đã dùng AWS.",
         alt="Khách truy cập đi qua Cloudflare vào tài khoản AWS của bạn, tới bộ cân bằng tải, máy chủ web EC2 và database RDS trong mạng riêng. Ảnh và backup nằm ở S3, CloudWatch theo dõi hệ thống và chi phí. Code mới được kiểm thử bằng GitHub Actions và chỉ lên thật khi bạn duyệt.",
         v=("Khách truy cập", ["điện thoại, máy tính"]), cf=("Cloudflare", ["DNS, chặn", "truy cập xấu"]), acc="Tài khoản AWS của bạn", acc2="mỗi người một quyền riêng (IAM)",
         lb=("Cân bằng tải", ["ALB, HTTPS"]), ec=("Máy chủ web", ["EC2, thêm máy", "khi đông khách"]), db=("Dữ liệu", ["RDS, mạng riêng"]), s3=("Lưu trữ", ["S3, ảnh và", "backup có khóa"]),
         mon=("Giám sát", ["CloudWatch,", "sự cố và chi phí"]), git=("Code mới", ["GitHub Actions,", "kiểm thử, build"]), ok="bạn duyệt",
         legend=["Lọc truy cập xấu trước khi vào AWS.", "Tài khoản đứng tên bạn, mỗi người một quyền riêng.", "Thêm máy khi đông khách, bớt máy khi vắng.",
                 "Database nằm trong mạng riêng.", "Backup được khóa, không ai xóa sớm được.", "Báo khi có sự cố và khi chi phí vượt mức bạn đặt."]),
    dict(tab="Mạng văn phòng", when="Cho công ty có người làm tại chỗ và làm từ xa.",
         alt="Hai đường internet và VPN cho người làm từ xa đi vào cặp router có firewall. Phía sau, nhân viên, máy chủ nội bộ và Wi-Fi khách nằm ở các mạng riêng. Hệ thống giám sát gửi cảnh báo về Telegram.",
         i1=("Internet 1", ["đường chính"]), i2=("Internet 2", ["chạy thay khi", "đường 1 hỏng"]), i2s=("Internet 2", ["chạy thay"]), rem=("Làm từ xa", ["đi qua VPN"]),
         rt="Router, firewall", rt2="dự phòng cho nhau", ra=("Router A", ["đang chạy"]), rb=("Router B", ["sẵn sàng"]),
         st=("Nhân viên", ["mạng riêng,", "đăng nhập hai lớp"]), srv=("Máy chủ nội bộ", ["chỉ mở cho", "người cần dùng"]), gu=("Wi-Fi khách", ["chỉ ra internet"]),
         mon=("Giám sát", ["mạng và router,", "báo về Telegram"]),
         legend=["Một đường internet hỏng, đường kia chạy thay.", "Hai router dự phòng cho nhau, firewall mặc định chặn.", "Người làm từ xa chỉ vào được qua VPN.",
                 "Phân quyền theo vai trò, thu hồi khi nghỉ việc.", "Khách không thấy mạng nội bộ.", "Báo khi đường truyền hoặc router có vấn đề."]),
]


def drawings(box, dot, way, marks, e):
    """Return [(wide, narrow), ...] in the order of the lists above."""
    def svg(d, body, h, cls, w, key):
        out = f'<svg class="dia {cls}" viewBox="0 0 {w} {h}" role="img" aria-label="{e(d["alt"])}">{marks}{"".join(body)}</svg>'
        for i in ("ga", "a"):  # marker ids must differ from one drawing to the next
            out = out.replace(f'id="{i}"', f'id="{i}-{key}"').replace(f"url(#{i})", f"url(#{i}-{key})")
        return out

    def frame(x, y, w, h, name, line, n):
        return (f'<rect class="f" x="{x}" y="{y}" width="{w}" height="{h}"/><text class="t l" x="{x + 18}" y="{y + 30}">{e(name)}</text>'
                f'<text class="s l" x="{x + 18}" y="{y + 51}">{e(line)}</text>' + dot(x + w, y, n))

    def note(x, y, s):
        return f'<text class="t l go" x="{x}" y="{y}">{e(s)}</text>'

    def stack(d, rows, key):
        """Phone version: rows from top to bottom. ("one", part, n), ("two", part, n, part, n, options), ("open", name, line, n), ("close",)."""
        o, y, end, start, last = [], 15 if rows[0][2] else 1, None, None, None  # room for a number on the first box
        for r in rows:
            kind, opt = r[0], r[-1] if isinstance(r[-1], dict) else {}
            if kind == "close":
                end += 24
                o.insert(0, frame(1, start[0], 324, end - start[0], *start[1:]))
                start, last = None, "frame"
                continue
            if end is not None:
                y = end + (0 if last == "open" else opt.get("gap", 36))
                xs = () if last == "open" else opt.get("links", (163,) if kind in ("one", "open") and last != "two" else (80, 250))
                o += [way(f"M{x} {end}V{y - 2}") for x in xs]
            if kind == "open":
                start, end = (y, *r[1:4]), y + 70
            elif kind == "one":
                h = 66 if len(r[1][1]) < 2 else 84
                o.append(box(60, y, 206, h, r[1], r[2]))
                end = y + h
            else:
                h = 66 if max(len(r[1][1]), len(r[3][1])) < 2 else 84
                x1, w1, x2, w2 = (18, 136, 174, 134) if start else (1, 156, 177, 148)
                o += [box(x1, y, w1, h, r[1], r[2]), box(x2, y, w2, h, r[3], r[4])]
                if opt.get("side"):
                    o.append(way(f"M{x1 + w1} {y + h / 2}H{x2 - 2}"))
                end = y + h
            last = kind
        if d.get("ok") and key == "aws":
            o.append(note(30, end + 24, f'→ {d["ok"]} → {d["ec"][0]}'))
            end += 26
        return svg(d, o, end + 6, "narrow", 340, key + "-n")

    def always_on(d):
        o = [box(1, 189, 160, 92, d["v"]), box(202, 189, 164, 92, d["cf"], 1), box(440, 60, 176, 92, d["a"], 2), box(440, 318, 176, 92, d["b"]),
             box(690, 60, 164, 92, d["db"], 3), box(690, 318, 164, 92, d["rep"], 4), box(920, 60, 166, 92, d["mon"], 6), box(920, 318, 166, 92, d["bk"], 5),
             way("M161 235H200"), way("M366 222H402V106H438"), way("M366 248H402V364H438"), way("M616 106H688"), way("M616 364H652V130H688"),
             way("M772 152V316", "w g"), note(786, 240, d["copy"]), way("M854 106H918"), way("M854 364H918")]
        n = [("one", d["v"], None), ("one", d["cf"], 1), ("two", d["a"], 2, d["b"], None), ("one", d["db"], 3, {"links": (110, 216)}), ("one", d["rep"], 4), ("two", d["bk"], 5, d["mon"], 6)]
        return svg(d, o, 470, "wide", 1100, "on"), stack(d, n, "on")

    def aws(d):
        o = [box(1, 110, 160, 92, d["v"]), box(202, 110, 150, 92, d["cf"], 1), frame(400, 16, 686, 420, d["acc"], d["acc2"], 2),
             box(424, 110, 164, 92, d["lb"]), box(642, 110, 164, 92, d["ec"], 3), box(860, 110, 190, 92, d["db"], 4), box(642, 310, 164, 92, d["mon"], 6), box(860, 310, 190, 92, d["s3"], 5), box(202, 310, 150, 92, d["git"]),
             way("M161 156H200"), way("M352 156H422"), way("M588 156H640"), way("M806 156H858"), way("M724 202V308"), way("M955 202V308"), way("M352 356H612V180H640", "w g"), note(424, 345, d["ok"])]
        n = [("one", d["v"], None), ("one", d["cf"], 1), ("open", d["acc"], d["acc2"], 2), ("one", d["lb"], None), ("one", d["ec"], 3), ("one", d["db"], 4), ("two", d["s3"], 5, d["mon"], 6), ("close",), ("one", d["git"], None, {"links": ()})]
        return svg(d, o, 470, "wide", 1100, "aws"), stack(d, n, "aws")

    def office(d):
        o = [box(1, 16, 176, 92, d["i1"], 1), box(1, 180, 176, 92, d["i2"]), box(1, 344, 176, 92, d["rem"], 3), frame(262, 16, 210, 420, d["rt"], d["rt2"], 2),
             box(287, 104, 160, 92, d["ra"]), box(287, 310, 160, 92, d["rb"]), '<path class="w g" d="M367 196V310"/>',
             box(570, 16, 210, 92, d["st"], 4), box(570, 180, 210, 92, d["srv"]), box(570, 344, 210, 92, d["gu"], 5), box(876, 180, 210, 92, d["mon"], 6),
             way("M177 62H260"), way("M177 226H260"), way("M177 390H260"), way("M472 226H568"), way("M521 226V62H568"), way("M521 226V390H568"), way("M780 226H874")]
        n = [("one", d["rem"], 3), ("two", d["i1"], 1, d["i2s"], None), ("open", d["rt"], d["rt2"], 2, {"links": (80, 250)}), ("two", d["ra"], None, d["rb"], None), ("close",),
             ("two", d["st"], 4, d["gu"], 5), ("two", d["srv"], None, d["mon"], 6, {"links": (80,), "side": True})]
        return svg(d, o, 470, "wide", 1100, "net"), stack(d, n, "net")

    return [always_on, aws, office]

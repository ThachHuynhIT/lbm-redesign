"""Static site generator for the LBM redesign demo.

Run:  python build.py
Writes Vietnamese pages to the repo root and English pages to /en.
All content lives in this file so both languages share one layout.
"""
from pathlib import Path
from html import escape

ROOT = Path(__file__).parent
def up():
    return asset("assets/img/")
OFFICIAL = "https://lbm-vn.vn/"
# Contact form: leave empty to open the visitor's email app (mailto).
# To receive submissions directly, create a free form on formspree.io (or similar)
# and paste its endpoint here, e.g. "https://formspree.io/f/abcdwxyz", then run build.py.
FORM_ENDPOINT = ""
FORM_EMAIL = "lbm@lbm-vn.vn"

PAGES = ["home", "about", "products", "projects", "shareholders", "contact"]
SLUG = {
    "vi": dict(home="index.html", about="gioi-thieu.html", products="san-pham.html",
               projects="cong-trinh.html", shareholders="co-dong.html", contact="lien-he.html"),
    "en": dict(home="index.html", about="about.html", products="products.html",
               projects="projects.html", shareholders="shareholders.html", contact="contact.html"),
}
L = "vi"  # current language, set by build loop


def t(vi, en):
    return vi if L == "vi" else en


def href(page, lang=None, anchor=""):
    """Relative link from the current language folder to a page in `lang`."""
    lang = lang or L
    target = SLUG[lang][page] + anchor
    if lang == L:
        return target
    return ("en/" + target) if lang == "en" else ("../" + target)


def asset(path):
    return ("" if L == "vi" else "../") + path


# ---------------------------------------------------------------- shared data
LINES = [  # id, colour var, vi, en
    ("concrete", "--concrete", "Bê tông thương phẩm", "Ready-mixed concrete"),
    ("brick", "--brick", "Gạch tuynel", "Tuynel brick"),
    ("stone", "--stone", "Đá xây dựng", "Construction stone"),
    ("kaolin", "--kaolin", "Cao lanh", "Kaolin"),
    ("bentonite", "--bentonite", "Bentonite", "Bentonite"),
    ("refractory", "--refractory", "Vật liệu chịu lửa", "Refractory materials"),
]

OLD_CAT = {
    "vi": dict(build="https://lbm-vn.vn/danh-muc/san-pham/vat-lieu-xay-dung/",
               refractory="https://lbm-vn.vn/danh-muc/san-pham/vat-lieu-chiu-lua/",
               kaolin="https://lbm-vn.vn/danh-muc/san-pham/cao-lanh/",
               bentonite="https://lbm-vn.vn/danh-muc/san-pham/bentonite/"),
    "en": dict(build="https://lbm-vn.vn/en/danh-muc/product/building-materials/",
               refractory="https://lbm-vn.vn/en/danh-muc/product/refractory-material/",
               kaolin="https://lbm-vn.vn/en/danh-muc/product/kaolin/",
               bentonite="https://lbm-vn.vn/en/danh-muc/product/bentonite-en/"),
}

# name_vi, name_en, address, investor, contractor, year, volume m3, grade, image
PROJECTS = [
    ("Nhà ga và cầu cảng sân bay Liên Khương", "Lien Khuong Airport terminal and apron",
     "Quốc lộ 20, Liên Nghĩa, Đức Trọng, Lâm Đồng", "Cụm Cảng hàng không miền Nam",
     "CTCP Đầu tư xây dựng Ngoại thương (2008); CTCP Xây dựng công trình Hàng không Việt Nam (2009)",
     "2008–2009", "12.400", "C35, C40 (MPa)", "San-bay-Lien-Khuong.jpg"),
    ("Quảng trường thành phố Đà Lạt", "Da Lat City Square (Lam Vien Square)",
     "TP. Đà Lạt, Lâm Đồng", "UBND thành phố Đà Lạt", "Công ty TNHH Xây dựng thương mại Thuận Việt",
     "2009", "17.500", "M300, M350", "Quang-truong-Dalat.jpg"),
    ("Trường Đại học Yersin Đà Lạt", "Da Lat Yersin University",
     "27 Tôn Thất Tùng, Phường 7, TP. Đà Lạt", "Hội đồng quản trị Trường Đại học Yersin", None,
     "2004", "13.600", "M250", "DH-Yersin.jpg"),
    ("Bệnh viện Hoàn Mỹ Đà Lạt", "Hoan My Hospital, Da Lat",
     "Đồi Long Thọ, Phường 10, TP. Đà Lạt", "Tập đoàn Y khoa Hoàn Mỹ", "CTCP Xây dựng và Đầu tư Phú Sĩ",
     "2005", "10.400", "M250", "benh-vien-hoan-my-da-lat-3.jpg"),
    ("Khách sạn Sài Gòn – Đà Lạt", "Saigon – Da Lat Hotel",
     "02 Hoàng Văn Thụ, TP. Đà Lạt", "CTCP Sài Gòn – Đà Lạt", "CTCP Cơ khí và Đầu tư xây dựng số 9",
     "2005", "6.500", "M300, M400", "Sai-gon-datlat.jpg"),
    ("Bưu điện trung tâm TP. Đà Lạt", "Da Lat Central Post Office",
     "02 Lê Đại Hành, Phường 1, TP. Đà Lạt", "Bưu điện tỉnh Lâm Đồng", None,
     "2007", "5.500", "M250", "buudientp-Dalat.jpg"),
    ("Khách sạn Ngọc Lan", "Ngoc Lan Hotel",
     "42 Nguyễn Chí Thanh, TP. Đà Lạt", "CTCP Đầu tư Thành Thành Công",
     "CTCP Đầu tư kiến trúc xây dựng Toàn Thịnh Phát", "2007", "4.500", "M250", "KS-Ngoc-Lan.gif"),
    ("TTTM Phan Chu Trinh (Khách sạn La Sapinette)", "Phan Chu Trinh Centre (La Sapinette Hotel)",
     "01 Phan Chu Trinh, Phường 9, TP. Đà Lạt", "CTCP Phát triển Nhà Thủ Đức",
     "CTCP Xây dựng và Kinh doanh Địa ốc Hòa Bình", "2008", "4.500", "M300",
     "khach-san-la-sapinette_Phan-chu-trinh.jpg"),
    ("Khách sạn Đà Lạt Plaza", "Da Lat Plaza Hotel",
     "19 Lê Đại Hành, Phường 1, TP. Đà Lạt", "CTCP Dịch vụ du lịch Đà Lạt",
     "CTCP Sông Đà – Chi nhánh TP. Hồ Chí Minh", "2008", "4.000", "M300", "Plaza.jpg"),
    ("Bảo tàng Lâm Đồng", "Lam Dong Museum",
     "04 Hùng Vương, Phường 10, TP. Đà Lạt", "Sở Văn hóa – Thể thao và Du lịch Lâm Đồng", None,
     "2009", "3.500", "M250", "bao-tang-lam-dong.jpg"),
    ("Khách sạn Dầu khí Vietsovpetro", "Vietsovpetro Hotel",
     "07 Hùng Vương, Phường 10, TP. Đà Lạt", "Tập đoàn Dầu khí Việt Nam",
     "CTCP Xây dựng Công nghiệp và Dân dụng Dầu khí", "2009", "3.500", "M300", "vietsovpetro.jpg"),
    ("Khu du lịch Dalat Terracotta", "Dalat Terracotta resort",
     "Hồ Tuyền Lâm, Phường 3, TP. Đà Lạt", "CTCP Bốn Mùa Tuyền Lâm", None,
     "2010", "3.300", "M250, M300", None),
    ("Khu du lịch Dalat Edensee", "Dalat Edensee resort",
     "Hồ Tuyền Lâm, Phường 3, TP. Đà Lạt", "Công ty Maico Đà Lạt", None,
     "2008", "2.250", "M250, M300", None),
    ("Bến xe liên tỉnh Phương Trang", "Phuong Trang interprovincial bus station",
     "01 Tô Hiến Thành, Phường 4, TP. Đà Lạt", "Công ty TNHH Vận tải Phương Trang", "Công ty TNHH An Phong",
     "2010", "2.140", "M150 – M300", "ben_xe_phuong_trang.jpg"),
    ("Cầu đường 3 tháng 2", "3 February Street bridge",
     "Đường 3/2, TP. Đà Lạt", "UBND thành phố Đà Lạt", "Công ty 508 (Chi nhánh IV)",
     "2009", "1.500", "C30, C50", None),
]

PARTNERS = [
    "Công ty TNHH Xây dựng Hoàng Liên Sơn", "Công ty TNHH TM Thuận Việt",
    "Công ty CP Xây lắp và Vật tư Xây dựng 2", "Công ty CP Đầu tư – XD và KDN Sài Gòn",
    "Công ty TNHH Thiết kế Đầu tư XD Phú Gia", "Công ty CP Đầu tư và Xây dựng 515",
    "Công ty TNHH Xây dựng An Phong", "Công ty TNHH Quốc Thanh",
    "Công ty TNHH Xây dựng Tân Việt Tín", "Công ty TNHH TV-XD-TM Tân Vinh Phúc",
    "Công ty TNHH MTV 59 BQP", "Công ty TNHH MTV 789 Miền Trung",
    "Công ty TNHH Sản xuất và TM Bạch Việt",
]

# Contact units: (heading vi, heading en, [(name vi, name en, address vi, address en, tel, fax)])
UNITS = [
    ("Xí nghiệp Bê tông Hiệp Lực 1", "Hiep Luc Concrete Enterprise 1", [
        ("Trạm bê tông LBM Cam Ly", "LBM Cam Ly Concrete Plant",
         "23 Nguyễn Đình Quân, Phường Cam Ly – Đà Lạt", "23 Nguyen Dinh Quan Street, Cam Ly Ward – Da Lat", "0263 3 554 022", None),
        ("Trạm bê tông LBM Hiệp An", "LBM Hiep An Concrete Plant",
         "Quốc lộ 20, Thôn Trung Hiệp, Xã Hiệp Thạnh", "National Highway 20, Trung Hiep Hamlet, Hiep Thanh Commune", "0263 3 554 022", None),
        ("Trạm bê tông LBM N’Thol Hạ", "LBM N’Thol Ha Concrete Plant",
         "Xã Tân Hội", "Tan Hoi Commune", "0263 3 554 022", None)]),
    ("Xí nghiệp Bê tông Hiệp Lực 2", "Hiep Luc Concrete Enterprise 2", [
        ("Trạm bê tông LBM Di Linh", "LBM Di Linh Concrete Plant",
         "Hiệp Thành 1, Xã Gia Hiệp", "Hiep Thanh 1, Gia Hiep Commune", "0263 3 554 022", None),
        ("Trạm bê tông LBM Đại Lào", "LBM Dai Lao Concrete Plant",
         "Thôn 3, Phường 3 Bảo Lộc", "Hamlet 3, Ward 3, Bao Loc", "0263 3 554 022", None),
        ("Trạm bê tông LBM Đạ Huoai", "LBM Da Huoai Concrete Plant",
         "Thôn 9, Xã Đạ Huoai", "Hamlet 9, Da Huoai Commune", "0263 3 554 022", None)]),
    ("Xí nghiệp Hiệp Tiến", "Hiep Tien Enterprise", [
        (None, None, "Tổ 6B, Phường 3 Bảo Lộc", "Group 6B, Ward 3, Bao Loc", "0263 3 868 559", "0263 3 868 555")]),
    ("Xí nghiệp Hiệp An", "Hiep An Enterprise", [
        (None, None, "Quốc lộ 20, Thôn Trung Hiệp, Xã Hiệp Thạnh", "National Highway 20, Trung Hiep Hamlet, Hiep Thanh Commune", "0263 3 840 872", "0263 3 840 069")]),
    ("Xí nghiệp Gạch ngói tuynel Thạnh Mỹ", "Thanh My Tuynel Brick and Tile Enterprise", [
        (None, None, "12 Trần Bình Trọng, Xã Đơn Dương", "12 Tran Binh Trong Street, Don Duong Commune", "0263 3 848 862", "0263 3 620 042")]),
    ("Công ty TNHH MTV Hiệp Thịnh Phát", "Hiep Thinh Phat One Member Co., Ltd.", [
        (None, None, "87 Phù Đổng Thiên Vương, Phường Lâm Viên – Đà Lạt", "87 Phu Dong Thien Vuong Street, Lam Vien Ward – Da Lat", "02633 832 511", None)]),
    ("Công ty TNHH MTV Bê tông LBM Đắk Nông", "LBM Dak Nong Concrete One Member Co., Ltd.", [
        ("Trạm bê tông LBM Nhân Cơ", "LBM Nhan Co Concrete Plant", "Thôn 12, Xã Nhân Cơ", "Hamlet 12, Nhan Co Commune", "0261 3 607 898", None),
        ("Trạm bê tông LBM Đắk Mil", "LBM Dak Mil Concrete Plant", "Xã Thuận An", "Thuan An Commune", "0261 3 607 898", None)]),
    ("Công ty TNHH Gạch Hiệp Thành", "Hiep Thanh Brick Co., Ltd.", [
        (None, None, "Số 14 thôn 6, Xã Gia Hiệp", "No. 14, Village 6, Gia Hiep Commune", "0263 3 872 002", "0263 3 872 205")]),
    ("Công ty TNHH MTV LBM Tân Phú", "LBM Tan Phu One Member Co., Ltd.", [
        (None, None, "Số 368 ấp Phú Hợp B, xã Phú Lâm, Đồng Nai", "No. 368, Phu Hop B Hamlet, Phu Lam Commune, Dong Nai", "0988 131 130", None)]),
    ("Công ty TNHH MTV LBM Lộc Sơn", "LBM Loc Son One Member Co., Ltd.", [
        (None, None, "Khu công nghiệp Lộc Sơn, Phường B’Lao", "Loc Son Industrial Park, B’Lao Ward", "0987 729 446", None)]),
]

HISTORY = [
    ("12/1999", "December 1999",
     "Cổ phần hóa đơn vị trực thuộc tại Di Linh thành CTCP Hiệp Thành (vốn điều lệ 12,6 tỷ đồng). Năm 2017 chuyển thành Công ty TNHH Gạch Hiệp Thành; LBM hiện nắm 94,39% vốn.",
     "An affiliated unit in Di Linh was equitized as Hiep Thanh JSC (charter capital VND 12.6 billion). In 2017 it became Hiep Thanh Brick Co., Ltd.; LBM now holds 94.39%."),
    ("2003", "2003",
     "Công ty Vật liệu xây dựng Lâm Đồng cổ phần hóa theo Quyết định 35/2003/QĐ-UB, vốn điều lệ 10 tỷ đồng, tăng lên 20 tỷ đồng vào quý 4/2004.",
     "Lam Dong Building Materials Company was equitized under Decision 35/2003/QĐ-UB with VND 10 billion in charter capital, raised to VND 20 billion in Q4 2004."),
    ("20/12/2006", "20 December 2006",
     "Cổ phiếu chính thức niêm yết tại Sở Giao dịch Chứng khoán TP. Hồ Chí Minh với mã LBM.",
     "Shares listed on the Ho Chi Minh City Stock Exchange under the ticker LBM."),
    ("2007", "2007",
     "Tăng vốn điều lệ lên 41,36 tỷ đồng và đổi tên thành Công ty CP Khoáng sản và Vật liệu xây dựng Lâm Đồng.",
     "Charter capital raised to VND 41.36 billion; renamed Lam Dong Minerals and Building Materials JSC."),
    ("2009", "2009",
     "Tăng vốn điều lệ lên 85 tỷ đồng; thành lập các xí nghiệp Bê tông Hiệp Lực 1 và 2, Gạch ngói tuynel Thạnh Mỹ, Hiệp An, Hiệp Tiến.",
     "Charter capital raised to VND 85 billion; branches set up: Hiep Luc Concrete 1 and 2, Thanh My Tuynel Brick, Hiep An and Hiep Tien."),
    ("01/10/2011", "1 October 2011",
     "Thành lập Công ty TNHH MTV Hiệp Thịnh Phát tại Đà Lạt (100% vốn LBM).",
     "Hiep Thinh Phat One Member Co., Ltd. founded in Da Lat, wholly owned by LBM."),
    ("2015–2016", "2015–2016",
     "Thành lập chi nhánh tại Đắk Nông (2015) và Công ty TNHH MTV Bê tông LBM Đắk Nông (2016).",
     "Dak Nong branch opened (2015), followed by LBM Dak Nong Concrete One Member Co., Ltd. (2016)."),
    ("4/2019", "April 2019", "Tăng vốn điều lệ lên 100 tỷ đồng.", "Charter capital raised to VND 100 billion."),
    ("2022", "2022",
     "Thành lập Công ty TNHH MTV LBM Tân Phú (tháng 3); tăng vốn điều lệ lên 200 tỷ đồng (tháng 9).",
     "LBM Tan Phu One Member Co., Ltd. founded (March); charter capital raised to VND 200 billion (September)."),
    ("4/2023", "April 2023", "Thành lập Công ty TNHH MTV LBM Lộc Sơn tại KCN Lộc Sơn, Bảo Lộc.",
     "LBM Loc Son One Member Co., Ltd. founded at Loc Son Industrial Park, Bao Loc."),
    ("7/2024", "July 2024", "Tăng vốn điều lệ lên 400 tỷ đồng.", "Charter capital raised to VND 400 billion."),
    ("6/2026", "June 2026", "Tăng vốn điều lệ lên 500 tỷ đồng.", "Charter capital raised to VND 500 billion."),
]

HOME_PROJECTS = [p for p in PROJECTS if p[8]]

STRATA = '<div class="strata" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i></div>'


# ---------------------------------------------------------------- layout
def layout(page, title, desc, body):
    nav_items = [("about", t("Giới thiệu", "About us")), ("products", t("Sản phẩm", "Products")),
                 ("projects", t("Công trình & đối tác", "Projects & partners")),
                 ("shareholders", t("Quan hệ cổ đông", "Shareholders")), ("contact", t("Liên hệ", "Contact"))]
    nav = "".join(
        f'<li><a href="{href(p)}"{" aria-current=\"page\"" if p == page else ""}>{n}</a></li>' for p, n in nav_items)
    other = "en" if L == "vi" else "vi"
    other_label = "English" if L == "vi" else "Tiếng Việt"
    lines_footer = "".join(f'<li><a href="{href("products", anchor="#" + i)}">{t(v, e)}</a></li>' for i, _, v, e in LINES)
    return f"""<!doctype html>
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="alternate" hreflang="{other}" href="{href(page, other)}">
<link rel="icon" href="{up()}2023/11/logo-LBM.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=Be+Vietnam+Pro:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{asset('assets/style.css')}">
</head>
<body>
<div class="demo">{t('Bản thiết kế mẫu, chưa phải website chính thức của LBM. Website chính thức:', 'Design preview, not LBM’s official website. Official site:')} <a href="{OFFICIAL}">lbm-vn.vn</a></div>
<header class="top">
  <div class="wrap">
    <a class="brand" href="{href('home')}">
      <img src="{up()}2023/11/logo-LBM.png" alt="LBM">
      <span>LBM<small>{t('Khoáng sản & VLXD Lâm Đồng', 'Lam Dong Minerals &amp; Building Materials')}</small></span>
    </a>
    <button class="menu-btn" aria-expanded="false" aria-controls="nav">Menu</button>
    <ul class="nav" id="nav">
      {nav}
      <li class="m-only"><a href="{href(page, other)}" hreflang="{other}">{other_label}</a></li>
      <li class="m-only"><a href="tel:18006199">{t('Gọi', 'Call')} 1800 6199</a></li>
    </ul>
    <a class="lang" href="{href(page, other)}" hreflang="{other}">{other_label}</a>
    <a class="hotline" href="tel:18006199">1800 6199</a>
  </div>
</header>
<main>
{body}
</main>
<footer>
  <div class="wrap">
    <div class="foot">
      <div>
        <a class="brand" href="{href('home')}"><img src="{up()}2023/11/logo-LBM.png" alt="LBM"><span>LBM</span></a>
        <p style="margin-top:16px">{t('Công ty Cổ phần Khoáng sản và Vật liệu xây dựng Lâm Đồng', 'Lam Dong Minerals and Building Materials Joint Stock Company')}</p>
        <p>{t('Mã cổ phiếu: LBM (HOSE)', 'Ticker: LBM (HOSE)')}</p>
      </div>
      <div>
        <h3>{t('Sản phẩm', 'Products')}</h3>
        <ul>{lines_footer}</ul>
      </div>
      <div>
        <h3>{t('Liên hệ', 'Contact')}</h3>
        <address>
          <span>{t('87 Phù Đổng Thiên Vương, Phường Lâm Viên – Đà Lạt, tỉnh Lâm Đồng', '87 Phu Dong Thien Vuong Street, Lam Vien – Da Lat Ward, Lam Dong Province, Vietnam')}</span>
          <a href="tel:18006199">{t('Tổng đài miễn phí', 'Free hotline')}: 1800 6199</a>
          <a href="tel:+842633554022">{t('Điện thoại', 'Tel')}: 0263 3 554 022</a>
          <span>Fax: 0263 3 830 142</span>
          <a href="mailto:lbm@lbm-vn.vn">lbm@lbm-vn.vn</a>
          <a href="https://www.facebook.com/LBMcompany">facebook.com/LBMcompany</a>
        </address>
      </div>
    </div>
    <p class="legal">© LBM · {t('Bản thiết kế mẫu', 'Design preview')}</p>
  </div>
</footer>
<nav class="mbar" aria-label="{t('Liên hệ nhanh', 'Quick contact')}">
  <a class="mbar-call" href="tel:18006199">{t('Gọi', 'Call')} 1800 6199</a>
  <a class="mbar-quote" href="{href('contact')}#form">{t('Yêu cầu báo giá', 'Get a quote')}</a>
</nav>
<script src="{asset('assets/main.js')}"></script>
</body>
</html>
"""


def page_hero(title, lead):
    return f"""<section class="page-hero"><div class="wrap">
  <h1>{title}</h1>
  <p class="lead">{lead}</p>
  {STRATA}
</div></section>"""


# ---------------------------------------------------------------- pages
def home():
    core_dp = {
        "kaolin": t("gốm sứ, men, sơn", "ceramics, glaze, paint filler"),
        "bentonite": t("nông nghiệp, luyện kim", "agriculture, metallurgy"),
        "refractory": t("lò nung, xi măng, thủy tinh", "kilns, cement, glass"),
        "brick": t("chuẩn kích thước, ít thấm", "precise, low permeability"),
        "stone": t("nhiều chủng loại", "all grades"),
        "concrete": "M100–M800 · C10–C80",
    }
    order = ["kaolin", "bentonite", "refractory", "brick", "stone", "concrete"]
    names = {i: t(v, e) for i, _, v, e in LINES}
    core = "".join(
        f'<a href="{href("products", anchor="#" + k)}"><span class="nm">{names[k]}</span><span class="dp">{core_dp[k]}</span></a>'
        for k in order)

    prods = [
        ("concrete", "Spbetong.webp", t("Mác bê tông M100 đến M800 (kG/cm², tiêu chuẩn Việt Nam) và C10 đến C80 (MPa, tiêu chuẩn Mỹ); dịch vụ bơm bê tông.",
                                       "Compressive strength M100 to M800 (kG/cm², Vietnam standard) and C10 to C80 (MPa, US standard), with pumping service.")),
        ("brick", "SPgach.webp", t("Kích thước tiêu chuẩn, màu sắc đẹp, chịu lực cao, độ thấm nước thấp.",
                                  "Precise shape and size, even color, high durability and low water permeability.")),
        ("stone", "SPda.webp", t("Nhiều chủng loại, phù hợp với nhiều mục đích sử dụng.",
                                "A full range of sizes and types for concrete, roads and foundations.")),
        ("kaolin", "Spcaolanh.webp", t("Phục vụ ngành gốm sứ, gạch men, sơn nước trong nước và xuất khẩu.",
                                      "For ceramic bodies, glazes and paint filler, for local and export markets.")),
        ("bentonite", "2019/08/San-pham-copy-460x400.webp", t("Chất lượng cao, ổn định cho nông nghiệp, công nghiệp, luyện kim, môi trường.",
                                                               "High, stable quality for agriculture, metallurgy and environmental uses.")),
        ("refractory", "SPsu.webp", t("Dùng trong luyện kim, sản xuất xi măng, thủy tinh, gốm sứ.",
                                     "For metallurgy, cement and glass production, and the ceramics industry.")),
    ]
    colour = {i: c for i, c, _, _ in LINES}
    prod_html = "".join(
        f'<a class="prod" href="{href("products", anchor="#" + k)}" style="--c:var({colour[k]})">'
        f'<div class="img"><img src="{up()}{img if "/" in img else "2018/11/" + img}" alt="{names[k]}" loading="lazy"></div>'
        f'<div class="txt"><h3>{names[k]}</h3><p>{txt}</p></div></a>' for k, img, txt in prods)

    mosaic = "".join(
        f'<figure><img src="{up()}2018/11/{p[8]}" alt="" loading="lazy"><figcaption>{t(p[0], p[1])}</figcaption></figure>'
        for p in HOME_PROJECTS[:10])

    reasons = [
        (t("Công nghệ hiện đại", "Modern equipment"), t("Máy móc, thiết bị chuyên dụng cho ra sản phẩm bảo đảm chất lượng với giá cạnh tranh.", "Specialized production technology delivers consistent quality at a reasonable price."), ""),
        (t("Đội ngũ giàu kinh nghiệm", "Experienced people"), t("Nhân viên có chuyên môn, nhiều kinh nghiệm, làm việc trách nhiệm và chuyên nghiệp.", "Our team has years of experience in each field and takes pride in reliable, professional service."), ""),
        (t("Lợi ích khách hàng là hàng đầu", "Your benefit comes first"), t("Hài hòa lợi ích công ty và khách hàng; bảo đảm chất lượng, số lượng và phục vụ 24/7.", "We balance our margins with your needs, and keep ordering and delivery running 24/7."), ""),
        (t("Phát huy giá trị truyền thống", "Tradition with standards"), t("Giữ gìn văn hóa công ty và duy trì Hệ thống quản lý chất lượng theo tiêu chuẩn.", "A working culture built on traditional and modern values, run under a certified quality system."), t("TCVN ISO 9001:2015", "TCVN ISO 9001:2018")),
        (t("Không ngừng cải tiến", "Always improving"), t("Luôn tìm kiếm cơ hội, khai thác tiềm năng và cải tiến chất lượng sản phẩm.", "We keep looking for better ways to bring value to every customer."), ""),
    ]
    reasons_html = "".join(
        f'<li><h3>{h}</h3><p>{p}</p>{f"<span class=tag>{tag}</span>" if tag else ""}</li>' for h, p, tag in reasons)

    return layout("home", t("LBM – Khoáng sản và Vật liệu xây dựng Lâm Đồng", "LBM – Lam Dong Minerals and Building Materials"),
                  t("Bê tông thương phẩm, gạch tuynel, đá xây dựng, cao lanh, bentonite và vật liệu chịu lửa từ Lâm Đồng. Tổng đài 1800 6199.",
                    "Ready-mixed concrete, tuynel brick, crushed stone, kaolin, bentonite and refractory ceramics from Lam Dong, Vietnam. Hotline 1800 6199."), f"""
<section class="hero">
  <div class="wrap">
    <div class="hero-copy">
      <h1>{t('Vật liệu xây dựng từ cao nguyên Lâm Đồng', 'Building materials from the Lam Dong highlands')}</h1>
      <p class="lead">{t('LBM cung cấp bê tông thương phẩm, gạch tuynel, đá xây dựng, vật liệu chịu lửa, cao lanh và bentonite trên khắp Việt Nam, đồng hành cùng khách hàng gần 30 năm.',
                         'LBM supplies ready-mixed concrete, tuynel brick, crushed stone, refractory ceramics, kaolin and bentonite across Vietnam, with more than 20 years of serving builders and industry.')}</p>
      <div class="cta">
        <a class="btn solid" href="{href('contact')}">{t('Yêu cầu báo giá', 'Request a quotation')}</a>
        <a class="btn" href="{href('products')}">{t('Xem sản phẩm', 'See our products')}</a>
      </div>
      <div class="facts">
        <div><b>{t('~30 năm', '20+')}</b><span>{t('đồng hành cùng khách hàng', 'years in service')}</span></div>
        <div><b>HOSE: LBM</b><span>{t('niêm yết từ 2006', 'listed since 2006')}</span></div>
        <div><b>24/7</b><span>{t('đặt hàng và giao hàng', 'ordering and delivery')}</span></div>
      </div>
    </div>
    <nav class="core" aria-label="{t('Sáu dòng vật liệu', 'Our six materials')}">{core}</nav>
  </div>
</section>

<section class="dark">
  <div class="wrap">
    <div class="two">
      <h2>{t('Luôn đồng hành cùng bạn, từ móng đến mái', 'Always with you, from foundation to finish')}</h2>
      <p class="lead">{t('LBM dẫn đầu thị trường bê tông tươi và là nhà cung cấp gạch xây dựng số một tại Lâm Đồng. Cao lanh, bentonite và sứ chịu nhiệt của LBM đã có mặt tại Hàn Quốc, Nhật Bản, Tây Ban Nha, Áo, Thái Lan và Indonesia.',
                         'LBM leads the ready-mixed concrete market and is the number one brick supplier in Lam Dong. Our kaolin, bentonite and refractory ceramics reach South Korea, Japan, Spain, Austria, Thailand and Indonesia.')}</p>
    </div>
    <div class="pillars">
      <article><h3>{t('Tầm nhìn', 'Vision')}</h3><p>{t('Sau 10 năm, trở thành công ty đa ngành hàng đầu Việt Nam và có chỗ đứng trên thị trường quốc tế.', 'Within ten years, to become one of Vietnam’s leading multinational companies with a foothold in the international market.')}</p></article>
      <article><h3>{t('Sứ mệnh', 'Mission')}</h3><p>{t('Thấu hiểu và cung cấp cho thị trường các sản phẩm chất lượng cao và dịch vụ chuyên nghiệp.', 'Understand and satisfy the market with high-quality products and professional service.')}</p></article>
      <article><h3>{t('Giá trị cốt lõi', 'Core values')}</h3><ul><li>{t('Thành thật', 'Honesty')}</li><li>{t('Thành tâm', 'Sincerity')}</li><li>{t('Tri ân', 'Gratitude')}</li></ul></article>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="head">
      <h2>{t('Sản phẩm và dịch vụ', 'Products and services')}</h2>
      <p class="lead">{t('Sáu dòng vật liệu, mỗi dòng có mỏ hoặc dây chuyền sản xuất và kiểm soát chất lượng riêng.', 'Six material lines, each with its own quarry or production line and quality control.')}</p>
    </div>
    <div class="products">{prod_html}</div>
  </div>
</section>

<section class="mist">
  <div class="wrap why-grid">
    <figure><img src="{up()}2018/11/P1000700_result.jpg" alt="{t('Công nhân tại xí nghiệp bê tông LBM', 'Worker at an LBM concrete plant')}" loading="lazy"></figure>
    <div>
      <h2 style="margin-bottom:40px">{t('Vì sao chọn LBM', 'Why builders choose LBM')}</h2>
      <ul class="rows">{reasons_html}</ul>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="head">
      <h2>{t('Công trình sử dụng vật liệu LBM', 'Projects built with our materials')}</h2>
      <a class="btn" href="{href('projects')}">{t('Xem tất cả công trình', 'See all projects')}</a>
    </div>
    <div class="proj">{mosaic}</div>
  </div>
</section>
{call_band()}
""")


def call_band():
    return f"""<section class="call">
  <div class="wrap">
    <div>
      <blockquote>{t('“LBM là nhà cung cấp chuyên nghiệp, đáng tin cậy của khách hàng.”', '“We are proud to be a professional, reliable supplier to our customers.”')}</blockquote>
      <p>{t('Bằng tinh thần không ngừng sáng tạo, cải tiến sản phẩm cùng đội ngũ tận tâm, LBM luôn mang đến cho khách hàng giá trị tốt nhất.', 'With continuous innovation and a team that brings vision, knowledge and expertise, we work to meet every customer’s expectations.')}</p>
    </div>
    <div>
      <a class="num" href="tel:18006199">1800 6199</a>
      <small>{t('Tổng đài đặt hàng miễn phí, tư vấn và báo giá', 'Free ordering hotline, for advice and quotations')}</small>
    </div>
  </div>
</section>"""


def about():
    record = [
        (t("Tên công ty", "Company name"), t("Công ty Cổ phần Khoáng sản và Vật liệu xây dựng Lâm Đồng", "Lam Dong Minerals and Building Materials Joint Stock Company")),
        (t("Tên viết tắt", "Short name"), "LBM"),
        (t("Mã cổ phiếu", "Ticker"), t("LBM, niêm yết tại HOSE", "LBM, listed on HOSE")),
        (t("Vốn điều lệ", "Charter capital"), t("500.000.000.000 đồng", "VND 500,000,000,000")),
        (t("Mã số thuế", "Business registration no."), "5800391633"),
        (t("Trụ sở chính", "Head office"), t("87 Phù Đổng Thiên Vương, Phường Lâm Viên – Đà Lạt, tỉnh Lâm Đồng", "87 Phu Dong Thien Vuong, Lam Vien Ward – Da Lat, Lam Dong Province")),
        (t("Người đại diện", "Representatives"), t("Ông Lê Đình Hiển, Chủ tịch HĐQT<br>Ông Lê Cao Quang, Tổng Giám đốc<br>Ông Nguyễn Quang Duyệt, Phó Tổng Giám đốc",
                                                   "Mr. Lê Đình Hiển, Chairman of the Board<br>Mr. Lê Cao Quang, General Director<br>Mr. Nguyễn Quang Duyệt, Deputy General Director")),
        ("Email", '<a href="mailto:lbm@lbm-vn.vn">lbm@lbm-vn.vn</a>'),
    ]
    rec = "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in record)
    factories = t(["Xí nghiệp Hiệp An", "Xí nghiệp Hiệp Tiến", "Xí nghiệp Bê tông Hiệp Lực", "Xí nghiệp Gạch tuynel Thạnh Mỹ"],
                  ["Hiep An factory", "Hiep Tien factory", "Hiep Luc concrete factory", "Thanh My tuynel brick factory"])
    subs = t(["Công ty TNHH MTV Hiệp Thịnh Phát", "Công ty TNHH MTV Bê tông LBM Đắk Nông", "Công ty TNHH Gạch Hiệp Thành", "Công ty TNHH MTV LBM Lộc Sơn", "Công ty TNHH MTV LBM Tân Phú"],
             ["Hiep Thinh Phat One Member Co., Ltd.", "LBM Dak Nong Concrete One Member Co., Ltd.", "Hiep Thanh Brick Co., Ltd.", "LBM Loc Son One Member Co., Ltd.", "LBM Tan Phu One Member Co., Ltd."])
    business = t(
        ["Khai thác đá, cát, sỏi, đất sét", "Sản xuất sản phẩm chịu lửa", "Sản xuất vật liệu xây dựng từ đất sét", "Sản xuất sản phẩm gốm sứ khác",
         "Sản xuất bê tông và sản phẩm từ bê tông, xi măng, thạch cao", "Xây dựng nhà để ở và nhà không để ở", "Chuẩn bị mặt bằng, phá dỡ, hoàn thiện công trình",
         "Bán buôn vật liệu, thiết bị lắp đặt trong xây dựng", "Vận tải hàng hóa bằng đường bộ", "Kho bãi, bốc xếp hàng hóa",
         "Cho thuê xe, máy móc và thiết bị", "Trồng rừng và ươm giống cây lâm nghiệp", "Chế biến gỗ và sản xuất đồ gỗ", "Kiểm tra và phân tích kỹ thuật"],
        ["Quarrying of stone, sand, gravel and clay", "Manufacture of refractory products", "Manufacture of clay building materials", "Manufacture of other ceramic products",
         "Manufacture of concrete, cement and plaster products", "Construction of residential and non-residential buildings", "Site preparation, demolition and finishing works",
         "Wholesale of construction materials and equipment", "Freight transport by road", "Warehousing and cargo handling",
         "Rental of vehicles, machinery and equipment", "Afforestation and forestry nurseries", "Wood processing and wooden products", "Technical testing and analysis"])
    hist = "".join(f"<li><b>{t(a, b)}</b><p>{t(c, d)}</p></li>" for a, b, c, d in HISTORY)

    return layout("about", t("Giới thiệu – LBM", "About us – LBM"),
                  t("Thông tin doanh nghiệp, ý nghĩa logo và lịch sử hình thành của Công ty LBM.", "Company profile, logo meaning and history of LBM."), f"""
{page_hero(t('Gần ba thập kỷ xây dựng cùng Lâm Đồng', 'Building alongside Lam Dong for decades'),
           t('LBM dẫn đầu thị trường bê tông tươi tại Lâm Đồng, mở rộng sang khu vực phía Nam tỉnh (Đắk Nông cũ) và các vùng lân cận, đồng thời là nhà cung cấp gạch xây dựng số một trong tỉnh.',
             'LBM leads the ready-mixed concrete market in Lam Dong, is expanding into the south of the province (formerly Dak Nong) and nearby regions, and is the province’s number one brick supplier.'))}

<section>
  <div class="wrap two">
    <div>
      <h2 style="margin-bottom:32px">{t('Thông tin doanh nghiệp', 'Company profile')}</h2>
      <dl class="record">{rec}</dl>
    </div>
    <div>
      <div class="photo"><img src="{up()}2018/11/Hinh-VP-chinh-600x400.jpg" alt="{t('Trụ sở chính LBM tại Đà Lạt', 'LBM head office in Da Lat')}" loading="lazy"></div>
      <p class="lead" style="margin-top:28px">{t('Các dòng sứ chịu nhiệt, cao lanh, bentonite đã tạo chỗ đứng vững chắc cho thương hiệu LBM tại thị trường trong nước và quốc tế, đặc biệt là Hàn Quốc, Nhật Bản, Tây Ban Nha, Áo, Thái Lan, Indonesia.',
                                                    'Refractory ceramics, kaolin and bentonite have given the LBM brand a solid position at home and abroad, especially in South Korea, Japan, Spain, Austria, Thailand and Indonesia.')}</p>
    </div>
  </div>
</section>

<section class="dark">
  <div class="wrap">
    <div class="two">
      <div>
        <h3 style="margin-bottom:16px">{t('Nhà máy, xí nghiệp', 'Factories')}</h3>
        <ul class="units-list">{''.join(f'<li>{x}</li>' for x in factories)}</ul>
      </div>
      <div>
        <h3 style="margin-bottom:16px">{t('Công ty con', 'Subsidiaries')}</h3>
        <ul class="units-list">{''.join(f'<li>{x}</li>' for x in subs)}</ul>
      </div>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="head"><h2>{t('Lĩnh vực kinh doanh', 'Business lines')}</h2><p class="lead">{t('Một số ngành nghề đăng ký, hoạt động trên toàn lãnh thổ Việt Nam.', 'Selected registered activities, carried out throughout Vietnam.')}</p></div>
    <ul class="cols">{''.join(f'<li>{x}</li>' for x in business)}</ul>
  </div>
</section>

<section class="mist">
  <div class="wrap logo-meaning">
    <img src="{up()}2023/11/logo-LBM.png" alt="{t('Logo LBM', 'LBM logo')}">
    <div>
      <h2 style="margin-bottom:24px">{t('Ý nghĩa logo', 'What our logo means')}</h2>
      <p class="lead" style="margin-bottom:28px">{t('Sự nhiệt huyết, tận tâm (xanh dương nhạt) trên nền tảng vững chắc, tin cậy (đỏ), cùng trí tuệ và sự trường tồn (xanh lá).',
                                                      'Enthusiasm and dedication (light blue) built on a solid, reliable foundation (red), together with intelligence and endurance (green).')}</p>
      <ul class="rows">
        <li><h3>{t('Tam giác cách điệu', 'Stylized triangle')}</h3><p>{t('Hình nhà Rông Tây Nguyên, cây thông Lâm Đồng và giản đồ pha ba thành phần trong công nghệ vật liệu nung.', 'The Rông house of the Central Highlands, the Lam Dong pine, and the ternary phase diagram used in fired-material technology.')}</p></li>
        <li><h3>{t('Ba đường cong', 'Three curves')}</h3><p>{t('Tạo thành hình tam giác, thể hiện sự sắp xếp của các hạt vật liệu.', 'Together they form a triangle, representing how material particles are arranged.')}</p></li>
        <li><h3>{t('Vòng tròn và ba đỉnh', 'Circle and three vertices')}</h3><p>{t('Vòng tròn là sự trọn vẹn; ba đỉnh phân bố đều tượng trưng cho Thiên – Địa – Nhân.', 'The circle stands for wholeness; the three evenly spaced vertices stand for Heaven, Earth and Humanity.')}</p></li>
      </ul>
    </div>
  </div>
</section>

<section>
  <div class="wrap two">
    <h2>{t('Lịch sử hình thành', 'Our history')}</h2>
    <ol class="timeline">{hist}</ol>
  </div>
</section>
{call_band()}
""")


def products():
    cat = OLD_CAT[L]
    more = t("Xem thông số kỹ thuật", "View technical details")
    data = {
        "concrete": (t("Bê tông tươi sản xuất tại các trạm trộn của LBM ở Đà Lạt, Đức Trọng, Di Linh, Bảo Lộc và khu vực Đắk Nông cũ, kèm đội xe vận chuyển và bơm bê tông.",
                       "Produced at LBM batching plants in Da Lat, Duc Trong, Di Linh, Bao Loc and the former Dak Nong area, with our own delivery and pump trucks."),
                     [("Spbetong.webp", t("Bê tông thương phẩm", "Ready-mixed concrete"),
                       t("Mác M100 đến M800 (kG/cm², TCVN) và C10 đến C80 (MPa, tiêu chuẩn Mỹ). Có dịch vụ bơm bê tông.", "Grades M100 to M800 (kG/cm², Vietnam standard) and C10 to C80 (MPa, US standard). Pumping service available."), cat["build"], True)]),
        "brick": (t("Gạch tuynel từ Xí nghiệp Thạnh Mỹ và Công ty Gạch Hiệp Thành.", "Tuynel brick from the Thanh My enterprise and Hiep Thanh Brick Co."),
                  [("Gach-tuynen-509x400.webp", t("Gạch tuynel 2, 4, 6 lỗ", "2, 4 and 6-hole tuynel bricks"),
                    t("Kích thước chính xác, màu sắc đẹp, chịu lực cao và độ thấm nước thấp.", "Precise shape and size, even color, high strength and low water permeability."), cat["build"], False)]),
        "stone": (t("Đá khai thác từ các mỏ của LBM tại Lâm Đồng.", "Quarried at LBM’s own sites in Lam Dong."),
                  [("da_moi.jpeg", t("Đá xây dựng", "Construction stone"),
                    t("Vùng nguyên liệu gồm mỏ Cam Ly (Đà Lạt), N’Thôl Hạ (Đức Trọng) và các mỏ khác. Nhiều chủng loại cho bê tông, đường, móng.", "Sources include the Cam Ly (Da Lat) and N’Thol Ha (Duc Trong) quarries. Many sizes for concrete, roads and foundations."), cat["build"], False)]),
        "kaolin": (t("Cao lanh phục vụ ngành gốm sứ, gạch men, sơn nước, vật liệu chịu lửa, cho thị trường trong nước và xuất khẩu.", "Kaolin for ceramics, tiles, paint and refractories, for domestic and export markets."),
                   [("thumb_cao_lanh_dqk_kaolin_dqk.jpeg", t("Cao lanh DQK", "Kaolin DQK"),
                     t("Nguyên liệu từ mỏ cao lanh Đa Quý – Trại Mát. Dùng làm nguyên liệu sản xuất vật liệu chịu lửa và xương gốm sứ.", "From the Da Quy – Trai Mat kaolin mine. Used in refractory production and ceramic bodies."), cat["kaolin"], False),
                    ("Cao-lanh-HTK-464x400.jpg", t("Cao lanh HTK", "Kaolin HTK"),
                     t("Cao lanh tinh lọc sản xuất tại Xí nghiệp Hiệp Tiến.", "Refined kaolin produced at the Hiep Tien enterprise."), cat["kaolin"], False)]),
        "bentonite": (t("Bentonite chất lượng cao, ổn định cho nông nghiệp, công nghiệp, luyện kim và môi trường.", "High, stable-quality bentonite for agriculture, industry, metallurgy and the environment."),
                      [("bentonite-722x400.jpg", t("Sản phẩm Bentonite", "Bentonite products"),
                        t("Sản xuất tại nhà máy Bentonite Di Linh.", "Produced at the Di Linh bentonite plant."), cat["bentonite"], False)]),
        "refractory": (t("Vật liệu chịu lửa cho luyện kim, xi măng, thủy tinh và gốm sứ.", "Refractories for metallurgy, cement, glass and ceramics."),
                       [("gach_chiu_lua.jpeg", t("Gạch chịu lửa", "Refractory bricks"),
                         t("Dùng rộng rãi trong xây dựng lò nung công nghiệp.", "Widely used to build industrial kilns."), cat["refractory"], False),
                        ("gach_xop_cach_nhiet.jpeg", t("Gạch xốp cách nhiệt", "Insulating bricks"),
                         t("Xây lò nung công nghiệp trong ngành luyện kim, thủy tinh, gốm sứ.", "For industrial kilns in metallurgy, glass and ceramics."), cat["refractory"], False),
                        ("bot_samot.jpeg", t("Bột sa mốt DQK-SM", "Chamotte DQK-SM"),
                         t("Nguyên liệu từ cao lanh Trại Mát, dùng trong sản xuất vật liệu chịu lửa.", "Made from Trai Mat kaolin, used to manufacture refractory materials."), cat["refractory"], False)]),
    }
    jump = "".join(f'<a href="#{i}" style="--c:var({c})">{t(v, e)}</a>' for i, c, v, e in LINES)
    blocks = ""
    for i, c, v, e in LINES:
        intro, items = data[i]
        quote = t("Yêu cầu báo giá", "Request a quote")
        cards = "".join(
            f'<article class="item{" contain" if contain else ""}"><img src="{up()}2018/11/{img}" alt="{escape(n)}" loading="lazy">'
            f'<div><h3>{n}</h3><p>{d}</p><div class="item-links"><a class="btn solid sm" href="{href("contact")}?sp={i}#form">{quote}</a>'
            f'<a href="{link}">{more}</a></div></div></article>'
            for img, n, d, link, contain in items)
        blocks += f"""<div class="line" id="{i}" style="--c:var({c})"><div class="wrap">
  <div class="line-head"><h2>{t(v, e)}</h2><p class="lead">{intro}</p></div>
  <div class="items{" solo" if len(items) == 1 else ""}">{cards}</div>
</div></div>"""
    return layout("products", t("Sản phẩm – LBM", "Products – LBM"),
                  t("Bê tông thương phẩm, gạch tuynel, đá xây dựng, cao lanh, bentonite và vật liệu chịu lửa của LBM.", "LBM ready-mixed concrete, tuynel brick, construction stone, kaolin, bentonite and refractories."), f"""
<section class="page-hero"><div class="wrap">
  <h1>{t('Sáu dòng vật liệu, một nhà cung cấp', 'Six materials, one supplier')}</h1>
  <p class="lead">{t('Từ mỏ đến công trình: LBM tự khai thác, sản xuất và giao hàng. Gọi 1800 6199 để được tư vấn và báo giá.', 'From quarry to site: LBM mines, produces and delivers. Call 1800 6199 for advice and a quotation.')}</p>
  <nav class="jump" aria-label="{t('Dòng sản phẩm', 'Product lines')}">{jump}</nav>
</div></section>
{blocks}
{call_band()}
""")


def projects():
    cards = ""
    for p in PROJECTS:
        img = f'<img src="{up()}2018/11/{p[8]}" alt="" loading="lazy">' if p[8] else ""
        contractor = f"<dt>{t('Thi công', 'Contractor')}</dt><dd>{p[4]}</dd>" if p[4] else ""
        cards += f"""<article class="pcard">{img}<div class="body">
  <h3>{t(p[0], p[1])}</h3>
  <div class="vol"><b>{p[6] if L == 'vi' else p[6].replace('.', ',')} m³</b><span>{t('bê tông mác', 'concrete grade')} {p[7]}</span></div>
  <dl><dt>{t('Năm', 'Year')}</dt><dd>{p[5]}</dd><dt>{t('Địa điểm', 'Location')}</dt><dd>{p[2]}</dd><dt>{t('Chủ đầu tư', 'Owner')}</dt><dd>{p[3]}</dd>{contractor}</dl>
</div></article>"""
    partners = "".join(f"<li>{x}</li>" for x in PARTNERS)
    return layout("projects", t("Công trình & đối tác – LBM", "Projects & partners – LBM"),
                  t("Các công trình tiêu biểu sử dụng bê tông LBM và đối tác của LBM.", "Landmark projects built with LBM concrete, and our partners."), f"""
{page_hero(t('Công trình mang dấu ấn LBM', 'Landmarks built with LBM'),
           t('Từ sân bay Liên Khương đến Quảng trường Lâm Viên, LBM tự hào là một phần tạo nên thành công cho công trình của khách hàng và đối tác.',
             'From Lien Khuong Airport to Lam Vien Square, LBM is proud to be part of our customers’ and partners’ success.'))}
<section>
  <div class="wrap">
    <div class="head"><h2>{t('Các công trình đã tham gia', 'Projects we supplied')}</h2><p class="lead">{t('Khối lượng bê tông và mác bê tông LBM cung cấp cho từng công trình.', 'Concrete volume and grade supplied by LBM to each project.')}</p></div>
    <div class="plist">{cards}</div>
  </div>
</section>
<section class="dark">
  <div class="wrap">
    <h2 style="margin-bottom:40px">{t('Một số đối tác tiêu biểu', 'Selected partners')}</h2>
    <ul class="partners">{partners}</ul>
  </div>
</section>
{call_band()}
""")


def shareholders():
    return layout("shareholders", t("Quan hệ cổ đông – LBM", "Shareholders – LBM"),
                  t("Thông tin cổ phiếu LBM và công bố thông tin cho cổ đông.", "LBM share information and disclosures for shareholders."), f"""
{page_hero(t('Quan hệ cổ đông', 'Shareholder relations'),
           t('LBM niêm yết trên Sở Giao dịch Chứng khoán TP. Hồ Chí Minh từ ngày 20/12/2006.', 'LBM has been listed on the Ho Chi Minh City Stock Exchange since 20 December 2006.'))}
<section>
  <div class="wrap">
    <div class="stock">
      <div><b>LBM</b><span>{t('Mã cổ phiếu tại HOSE', 'Ticker on HOSE')}</span></div>
      <div><b>{t('500 tỷ đồng', 'VND 500 bn')}</b><span>{t('Vốn điều lệ (từ 6/2026)', 'Charter capital (since June 2026)')}</span></div>
      <div><b>2006</b><span>{t('Năm niêm yết', 'Year listed')}</span></div>
    </div>
  </div>
</section>
<section class="mist">
  <div class="wrap">
    <div class="head"><h2>{t('Công bố thông tin', 'Disclosures')}</h2><p class="lead">{t('Tài liệu công bố thông tin hiện được lưu trên website chính thức của LBM.', 'Disclosure documents are currently hosted on LBM’s official website.')}</p></div>
    <div class="docs">
      <a class="doc" href="https://lbm-vn.vn/thong-bao-dinh-ky/"><h3>{t('Thông báo định kỳ', 'Periodic disclosures')}</h3><p>{t('Báo cáo tài chính, báo cáo thường niên, báo cáo quản trị và tài liệu Đại hội đồng cổ đông.', 'Financial statements, annual reports, governance reports and AGM documents.')}</p><span>{t('Mở trên lbm-vn.vn', 'Open on lbm-vn.vn')}</span></a>
      <a class="doc" href="https://lbm-vn.vn/thong-bao-bat-thuong/"><h3>{t('Thông báo bất thường', 'Ad hoc disclosures')}</h3><p>{t('Các công bố thông tin bất thường theo quy định.', 'Extraordinary announcements as required by regulation.')}</p><span>{t('Mở trên lbm-vn.vn', 'Open on lbm-vn.vn')}</span></a>
    </div>
  </div>
</section>
""")


def contact_form():
    opts = "".join(f'<option value="{i}">{t(v, e)}</option>' for i, _, v, e in LINES)
    return f"""<form class="form" id="form" novalidate data-endpoint="{FORM_ENDPOINT}" data-email="{FORM_EMAIL}"
      data-ok="{t('Đã gửi. LBM sẽ liên hệ lại với bạn sớm.', 'Sent. LBM will get back to you soon.')}"
      data-mail="{t('Ứng dụng email của bạn đã mở với nội dung yêu cầu. Bấm Gửi trong ứng dụng email để hoàn tất.', 'Your email app has opened with your request. Press Send there to finish.')}"
      data-fail="{t('Chưa gửi được. Kiểm tra kết nối mạng rồi thử lại, hoặc gọi 1800 6199.', 'Couldn’t send. Check your connection and try again, or call 1800 6199.')}"
      data-subject="{t('Yêu cầu báo giá từ website', 'Quote request from website')}">
  <h2>{t('Gửi yêu cầu báo giá', 'Request a quotation')}</h2>
  <p class="form-note">{t('Để lại thông tin, bộ phận kinh doanh sẽ gọi lại cho bạn. Ô có dấu * là bắt buộc.', 'Leave your details and our sales team will call you back. Fields marked * are required.')}</p>
  <div class="field"><label for="f-name">{t('Họ và tên', 'Full name')} *</label>
    <input id="f-name" name="name" autocomplete="name" required data-msg="{t('Nhập họ và tên của bạn.', 'Enter your name.')}"></div>
  <div class="field-row">
    <div class="field"><label for="f-phone">{t('Số điện thoại', 'Phone')} *</label>
      <input id="f-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required pattern="[0-9+ .()-]{{9,}}" data-msg="{t('Nhập số điện thoại, ít nhất 9 chữ số.', 'Enter a phone number with at least 9 digits.')}"></div>
    <div class="field"><label for="f-email">Email</label>
      <input id="f-email" name="email" type="email" autocomplete="email" data-msg="{t('Email chưa đúng định dạng, ví dụ ten@congty.vn.', 'Enter an email like name@company.com.')}"></div>
  </div>
  <div class="field"><label for="f-product">{t('Sản phẩm quan tâm', 'Product')}</label>
    <select id="f-product" name="product"><option value="">{t('Chọn sản phẩm', 'Choose a product')}</option>{opts}<option value="other">{t('Khác', 'Other')}</option></select></div>
  <div class="field"><label for="f-msg">{t('Nội dung', 'Message')} *</label>
    <textarea id="f-msg" name="message" rows="5" required placeholder="{t('Ví dụ: cần 40 m³ bê tông M300 giao tại Đà Lạt ngày 15/12', 'e.g. 40 m³ of M300 concrete delivered to Da Lat on 15 Dec')}" data-msg="{t('Cho LBM biết bạn cần gì.', 'Tell us what you need.')}"></textarea></div>
  <button class="btn solid" type="submit">{t('Gửi yêu cầu', 'Send request')}</button>
  <p class="form-status" role="status" aria-live="polite"></p>
</form>"""


def contact():
    units = ""
    for hv, he, items in UNITS:
        lis = ""
        for nv, ne, av, ae, tel, fax in items:
            name = f"<strong>{t(nv, ne)}</strong>" if nv else ""
            faxs = f"<br>Fax: {fax}" if fax else ""
            lis += f'<li>{name}{t(av, ae)}<br><a href="tel:{tel.replace(" ", "")}">{t("ĐT", "Tel")}: {tel}</a>{faxs}</li>'
        units += f'<article class="unit"><h3>{t(hv, he)}</h3><ul>{lis}</ul></article>'
    return layout("contact", t("Liên hệ – LBM", "Contact – LBM"),
                  t("Địa chỉ, số điện thoại trụ sở chính và các đơn vị thành viên của LBM.", "Addresses and phone numbers for LBM’s head office and member units."), f"""
{page_hero(t('Liên hệ với LBM', 'Contact LBM'),
           t('Gọi tổng đài miễn phí để đặt hàng, được tư vấn và báo giá, hoặc liên hệ trực tiếp đơn vị gần bạn nhất.', 'Call our free hotline to order or get advice and a quotation, or reach the unit nearest you.'))}
<section>
  <div class="wrap hq">
    <address>
      <h2 style="margin-bottom:24px">{t('Trụ sở chính', 'Head office')}</h2>
      <p><strong>{t('Công ty CP Khoáng sản và VLXD Lâm Đồng', 'Lam Dong Minerals and Building Materials JSC')}</strong></p>
      <p>{t('87 Phù Đổng Thiên Vương, Phường Lâm Viên – Đà Lạt, tỉnh Lâm Đồng', '87 Phu Dong Thien Vuong Street, Lam Vien – Da Lat Ward, Lam Dong Province, Vietnam')}</p>
      <a class="num" href="tel:18006199">1800 6199</a>
      <p>{t('Tổng đài đặt hàng miễn phí', 'Free ordering hotline')}</p>
      <p style="margin-top:20px">{t('Điện thoại', 'Tel')}: <a href="tel:+842633554022">0263 3 554 022</a><br>Fax: 0263 3 830 142<br>Email: <a href="mailto:lbm@lbm-vn.vn">lbm@lbm-vn.vn</a><br>Fanpage: <a href="https://www.facebook.com/LBMcompany">facebook.com/LBMcompany</a></p>
    </address>
    {contact_form()}
  </div>
</section>
<section class="map-band">
  <div class="wrap">
    <iframe class="map" title="{t('Bản đồ trụ sở LBM', 'Map of LBM head office')}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
      src="https://www.google.com/maps?q=87+Ph%C3%B9+%C4%90%E1%BB%95ng+Thi%C3%AAn+V%C6%B0%C6%A1ng,+%C4%90%C3%A0+L%E1%BA%A1t&output=embed"></iframe>
  </div>
</section>
<section class="mist">
  <div class="wrap">
    <div class="head"><h2>{t('Đơn vị thành viên', 'Member units')}</h2><p class="lead">{t('Các xí nghiệp, trạm bê tông và công ty con tại Lâm Đồng và Đồng Nai.', 'Enterprises, concrete plants and subsidiaries in Lam Dong and Dong Nai.')}</p></div>
    <div class="units">{units}</div>
  </div>
</section>
""")


BUILDERS = dict(home=home, about=about, products=products, projects=projects, shareholders=shareholders, contact=contact)

if __name__ == "__main__":
    for lang in ("vi", "en"):
        L = lang
        outdir = ROOT if lang == "vi" else ROOT / "en"
        outdir.mkdir(exist_ok=True)
        for p in PAGES:
            (outdir / SLUG[lang][p]).write_text(BUILDERS[p](), encoding="utf-8")
            print("wrote", (outdir / SLUG[lang][p]).relative_to(ROOT))

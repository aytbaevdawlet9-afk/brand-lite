from datetime import datetime
import json
import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import requests

app = FastAPI(title="Brand-Lite Portfolio API (10 Languages)")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BOT_TOKEN = os.getenv("BOT_TOKEN", "9107034728:AAEZkhmlWarjp1nt7iTCZ9lRoNOtbxPfV9g")
ADMIN_CHAT_IDS = [
    os.getenv("ADMIN_CHAT_1", "@Start_qr"),
    os.getenv("ADMIN_CHAT_2", "@dawletaytbaev"),
]

PORTFOLIO_FILE = "portfolio.json"
ORDERS_FILE = "orders.json"
TRANSLATIONS_FILE = "translations.json"

DEFAULT_PROJECTS = [
    {
        "id": 1,
        "title": "Brand-Lite Agency",
        "category": "Web / Landing",
        "description": "Zakazga sayt tayyorlash va mijozlarni jalb qilish uchun asosiy platforma.",
        "tech": ["HTML", "CSS", "JavaScript", "Vercel"],
        "link": "https://brand-lite.vercel.app",
    },
    {
        "id": 2,
        "title": "Brand-Lite Telegram Bot",
        "category": "Telegram Bot",
        "description": "Mijozlardan zakaz qabul qilish va tezkor bog'lanish boti.",
        "tech": ["Python", "Telegram API"],
        "link": "https://t.me/brand_lite_bot",
    },
    {
        "id": 3,
        "title": "E-Commerce Do'kon",
        "category": "Web App",
        "description": "Savatcha, filter va JSON API asosida ishlovchi onlayn do'kon prototipi.",
        "tech": ["JavaScript", "Python", "JSON"],
        "link": "https://brand-lite.vercel.app",
    },
]

DEFAULT_TRANSLATIONS = {
    "uz": {
        "name": "O‘zbekcha",
        "dir": "ltr",
        "nav_portfolio": "Portfolio",
        "nav_order": "Zakaz berish",
        "nav_tg": "Telegram Bot",
        "hero_title_pre": "Biznesingiz uchun zamonaviy",
        "hero_title_span": "sayt va botlar",
        "hero_desc": "Brand-Lite — zakazga web-saytlar, portfolio, landing page va Telegram botlar tayyorlash xizmati.",
        "btn_tg": "@brand_lite_bot ga o‘tish",
        "btn_site": "Asosiy saytga kirish",
        "portfolio_title": "Tayyor ishlar (Portfolio)",
        "order_title": "Sayt zakaz qilish",
        "label_name": "Ismingiz",
        "ph_name": "Masalan: Dawlet",
        "label_contact": "Telegram username yoki Telefon",
        "ph_contact": "@username yoki +998...",
        "label_service": "Xizmat turi",
        "label_message": "Loyiha haqida qisqacha",
        "ph_message": "Qanday sayt kerakligini yozing...",
        "btn_submit": "Zakaz yuborish (JSON API)",
        "sending": "Yuborilmoqda...",
        "order_ok": "Zakazingiz qabul qilindi! Tez orada bog'lanamiz.",
        "order_err": "API ga ulanib bo‘lmadi.",
        "card_link": "Ko‘rish ->",
        "services": ["Landing Page", "Portfolio Sayt", "Telegram Bot", "To'liq Web Ilova"],
    },
    "kaa": {
        "name": "Qoraqalpoqsha",
        "dir": "ltr",
        "nav_portfolio": "Portfolio",
        "nav_order": "Buyırtpa beriw",
        "nav_tg": "Telegram Bot",
        "hero_title_pre": "Biznesińiz ushın zamanagóy",
        "hero_title_span": "sayt hám botlar",
        "hero_desc": "Brand-Lite — buyırtpaǵa web-saytlar, portfolio, landing page hám Telegram botlar tayarlaw xızmeti.",
        "btn_tg": "@brand_lite_bot qa ótiw",
        "btn_site": "Tiykarǵı saytqa kiriw",
        "portfolio_title": "Tayın jumıslar (Portfolio)",
        "order_title": "Sayt buyırtpa beriw",
        "label_name": "Atıńız",
        "ph_name": "Mısalı: Dawlet",
        "label_contact": "Telegram username yamasa Telefon",
        "ph_contact": "@username yamasa +998...",
        "label_service": "Xızmet túri",
        "label_message": "Joybar haqqında qısqasha",
        "ph_message": "Qanday sayt kerekligin jazıń...",
        "btn_submit": "Buyırtpa jiberiw (JSON API)",
        "sending": "Jiberilmekte...",
        "order_ok": "Buyırtpańız qabıl etildi! Jaqında baylanısamız.",
        "order_err": "API ge jalǵanıp bolmadı.",
        "card_link": "Kóriw ->",
        "services": ["Landing Page", "Portfolio Sayt", "Telegram Bot", "Tolıq Web Qosımsha"],
    },
    "kk": {
        "name": "Қазақша",
        "dir": "ltr",
        "nav_portfolio": "Портфолио",
        "nav_order": "Тапсырыс беру",
        "nav_tg": "Telegram Bot",
        "hero_title_pre": "Бизнесіңізге заманауи",
        "hero_title_span": "сайт пен боттар",
        "hero_desc": "Brand-Lite — тапсырыспен веб-сайттар, портфолио, landing page және Telegram боттар жасау қызметі.",
        "btn_tg": "@brand_lite_bot-қа өту",
        "btn_site": "Негізгі сайтқа кіру",
        "portfolio_title": "Дайын жұмыстар (Портфолио)",
        "order_title": "Сайтқа тапсырыс беру",
        "label_name": "Атыңыз",
        "ph_name": "Мысалы: Dawlet",
        "label_contact": "Telegram username немесе Телефон",
        "ph_contact": "@username немесе +7...",
        "label_service": "Қызмет түрі",
        "label_message": "Жоба туралы қысқаша",
        "ph_message": "Қандай сайт керегін жазыңыз...",
        "btn_submit": "Тапсырыс жіберу (JSON API)",
        "sending": "Жіберілуде...",
        "order_ok": "Тапсырысыңыз қабылданды! Жақында хабарласамыз.",
        "order_err": "API-ге қосылу мүмкін болмады.",
        "card_link": "Көру ->",
        "services": ["Landing Page", "Портфолио Сайт", "Telegram Бот", "Толық Web Қосымша"],
    },
    "ru": {
        "name": "Русский",
        "dir": "ltr",
        "nav_portfolio": "Портфолио",
        "nav_order": "Заказать",
        "nav_tg": "Telegram Bot",
        "hero_title_pre": "Современные для бизнеса",
        "hero_title_span": "сайты и боты",
        "hero_desc": "Brand-Lite — разработка сайтов под заказ, портфолио, лендингов и Telegram-ботов.",
        "btn_tg": "Перейти в @brand_lite_bot",
        "btn_site": "Открыть основной сайт",
        "portfolio_title": "Готовые работы (Портфолио)",
        "order_title": "Заказать сайт",
        "label_name": "Ваше имя",
        "ph_name": "Например: Dawlet",
        "label_contact": "Telegram username или Телефон",
        "ph_contact": "@username или +7...",
        "label_service": "Тип услуги",
        "label_message": "Кратко о проекте",
        "ph_message": "Опишите, какой сайт вам нужен...",
        "btn_submit": "Отправить заказ (JSON API)",
        "sending": "Отправка...",
        "order_ok": "Заказ принят! Скоро свяжемся с вами.",
        "order_err": "Не удалось подключиться к API.",
        "card_link": "Смотреть ->",
        "services": ["Landing Page", "Сайт-портфолио", "Telegram-бот", "Веб-приложение"],
    },
    "en": {
        "name": "English",
        "dir": "ltr",
        "nav_portfolio": "Portfolio",
        "nav_order": "Order Now",
        "nav_tg": "Telegram Bot",
        "hero_title_pre": "Modern for your business",
        "hero_title_span": "websites & bots",
        "hero_desc": "Brand-Lite — custom websites, portfolios, landing pages, and Telegram bots on demand.",
        "btn_tg": "Open @brand_lite_bot",
        "btn_site": "Visit main site",
        "portfolio_title": "Selected Work (Portfolio)",
        "order_title": "Order a Website",
        "label_name": "Your Name",
        "ph_name": "e.g. Dawlet",
        "label_contact": "Telegram username or Phone",
        "ph_contact": "@username or +1...",
        "label_service": "Service Type",
        "label_message": "Project Summary",
        "ph_message": "Tell us what kind of website you need...",
        "btn_submit": "Send Order (JSON API)",
        "sending": "Sending...",
        "order_ok": "Order received! We will contact you shortly.",
        "order_err": "Could not reach the API.",
        "card_link": "View ->",
        "services": ["Landing Page", "Portfolio Site", "Telegram Bot", "Full Web App"],
    },
    "zh": {
        "name": "中文",
        "dir": "ltr",
        "nav_portfolio": "作品集",
        "nav_order": "立即下单",
        "nav_tg": "Telegram Bot",
        "hero_title_pre": "为您的业务打造现代化",
        "hero_title_span": "网站与机器人",
        "hero_desc": "Brand-Lite — 定制网站、作品集、落地页与 Telegram 机器人开发服务。",
        "btn_tg": "前往 @brand_lite_bot",
        "btn_site": "访问主站",
        "portfolio_title": "精选案例（作品集）",
        "order_title": "定制网站下单",
        "label_name": "您的姓名",
        "ph_name": "例如：Dawlet",
        "label_contact": "Telegram 用户名或电话",
        "ph_contact": "@username 或电话...",
        "label_service": "服务类型",
        "label_message": "项目简述",
        "ph_message": "请描述您需要的网站类型...",
        "btn_submit": "提交订单 (JSON API)",
        "sending": "正在发送...",
        "order_ok": "订单已收到！我们将尽快联系您。",
        "order_err": "无法连接 API。",
        "card_link": "查看 ->",
        "services": ["落地页", "作品集网站", "Telegram 机器人", "完整 Web 应用"],
    },
    "tr": {
        "name": "Türkçe",
        "dir": "ltr",
        "nav_portfolio": "Portföy",
        "nav_order": "Sipariş Ver",
        "nav_tg": "Telegram Bot",
        "hero_title_pre": "İşiniz için modern",
        "hero_title_span": "siteler ve botlar",
        "hero_desc": "Brand-Lite — özel web siteleri, portföy, landing page ve Telegram bot geliştirme.",
        "btn_tg": "@brand_lite_bot'a git",
        "btn_site": "Ana siteye gir",
        "portfolio_title": "Hazır İşler (Portföy)",
        "order_title": "Site Siparişi",
        "label_name": "Adınız",
        "ph_name": "Örn: Dawlet",
        "label_contact": "Telegram kullanıcı adı veya Telefon",
        "ph_contact": "@username veya +90...",
        "label_service": "Hizmet Türü",
        "label_message": "Proje Özeti",
        "ph_message": "Nasıl bir site istediğinizi yazın...",
        "btn_submit": "Sipariş Gönder (JSON API)",
        "sending": "Gönderiliyor...",
        "order_ok": "Siparişiniz alındı! Kısa sürede dönüş yapacağız.",
        "order_err": "API bağlantısı kurulamadı.",
        "card_link": "Gör ->",
        "services": ["Landing Page", "Portföy Sitesi", "Telegram Bot", "Tam Web Uygulaması"],
    },
    "de": {
        "name": "Deutsch",
        "dir": "ltr",
        "nav_portfolio": "Portfolio",
        "nav_order": "Bestellen",
        "nav_tg": "Telegram Bot",
        "hero_title_pre": "Modern für Ihr Unternehmen",
        "hero_title_span": "Websites & Bots",
        "hero_desc": "Brand-Lite — Websites nach Maß, Portfolios, Landingpages und Telegram-Bots.",
        "btn_tg": "Zu @brand_lite_bot",
        "btn_site": "Hauptseite öffnen",
        "portfolio_title": "Referenzen (Portfolio)",
        "order_title": "Website bestellen",
        "label_name": "Ihr Name",
        "ph_name": "z. B. Dawlet",
        "label_contact": "Telegram-Name oder Telefon",
        "ph_contact": "@username oder +49...",
        "label_service": "Leistungsart",
        "label_message": "Kurzbeschreibung",
        "ph_message": "Welche Website wünschen Sie?",
        "btn_submit": "Bestellung senden (JSON API)",
        "sending": "Wird gesendet...",
        "order_ok": "Bestellung eingegangen! Wir melden uns bald.",
        "order_err": "Keine Verbindung zur API.",
        "card_link": "Ansehen ->",
        "services": ["Landingpage", "Portfolio-Seite", "Telegram-Bot", "Komplette Web-App"],
    },
    "fr": {
        "name": "Français",
        "dir": "ltr",
        "nav_portfolio": "Portfolio",
        "nav_order": "Commander",
        "nav_tg": "Telegram Bot",
        "hero_title_pre": "Modernes pour votre activité",
        "hero_title_span": "sites & bots",
        "hero_desc": "Brand-Lite — sites sur mesure, portfolios, landing pages et bots Telegram.",
        "btn_tg": "Ouvrir @brand_lite_bot",
        "btn_site": "Voir le site principal",
        "portfolio_title": "Réalisations (Portfolio)",
        "order_title": "Commander un site",
        "label_name": "Votre nom",
        "ph_name": "Ex. : Dawlet",
        "label_contact": "Pseudo Telegram ou Téléphone",
        "ph_contact": "@username ou +33...",
        "label_service": "Type de service",
        "label_message": "Résumé du projet",
        "ph_message": "Décrivez le site souhaité...",
        "btn_submit": "Envoyer (JSON API)",
        "sending": "Envoi...",
        "order_ok": "Commande reçue ! Nous vous contacterons vite.",
        "order_err": "Connexion API impossible.",
        "card_link": "Voir ->",
        "services": ["Landing Page", "Site Portfolio", "Bot Telegram", "Application Web"],
    },
    "ar": {
        "name": "العربية",
        "dir": "rtl",
        "nav_portfolio": "الأعمال",
        "nav_order": "اطلب الآن",
        "nav_tg": "Telegram Bot",
        "hero_title_pre": "عصرية لأعمالك",
        "hero_title_span": "مواقع وبوتات",
        "hero_desc": "Brand-Lite — تصميم مواقع حسب الطلب، معرض أعمال، صفحات هبوط وبوتات تيليجرام.",
        "btn_tg": "الانتقال إلى @brand_lite_bot",
        "btn_site": "فتح الموقع الرئيسي",
        "portfolio_title": "أعمال مختارة (Portfolio)",
        "order_title": "طلب موقع إلكتروني",
        "label_name": "الاسم",
        "ph_name": "مثال: Dawlet",
        "label_contact": "معرف تيليجرام أو الهاتف",
        "ph_contact": "@username أو هاتف...",
        "label_service": "نوع الخدمة",
        "label_message": "نبذة عن المشروع",
        "ph_message": "اكتب تفاصيل الموقع المطلوب...",
        "btn_submit": "إرسال الطلب (JSON API)",
        "sending": "جارٍ الإرسال...",
        "order_ok": "تم استلام طلبك! سنتواصل معك قريبًا.",
        "order_err": "تعذر الاتصال بـ API.",
        "card_link": "عرض ->",
        "services": ["صفحة هبوط", "موقع أعمال", "بوت تيليجرام", "تطبيق ويب كامل"],
    },
}


def ensure_files():
    if not os.path.exists(PORTFOLIO_FILE):
        with open(PORTFOLIO_FILE, "w", encoding="utf-8") as f:
            json.dump(DEFAULT_PROJECTS, f, ensure_ascii=False, indent=4)
    if not os.path.exists(ORDERS_FILE):
        with open(ORDERS_FILE, "w", encoding="utf-8") as f:
            json.dump([], f, ensure_ascii=False, indent=4)
    if not os.path.exists(TRANSLATIONS_FILE):
        with open(TRANSLATIONS_FILE, "w", encoding="utf-8") as f:
            json.dump(DEFAULT_TRANSLATIONS, f, ensure_ascii=False, indent=4)


ensure_files()


class Order(BaseModel):
    name: str
    phone_or_tg: str
    service: str
    message: str
    lang: str = "uz"


def send_telegram_alerts(order: dict) -> list[dict]:
    text = (
        f"🆕 <b>Yangi zakaz! (Brand-Lite Portfolio)</b>\n\n"
        f"🆔 <b>ID:</b> #{order['id']}\n"
        f"🌐 <b>Til:</b> {order.get('lang', 'uz')}\n"
        f"👤 <b>Ism:</b> {order['name']}\n"
        f"📞 <b>Aloqa:</b> {order['phone_or_tg']}\n"
        f"🛠 <b>Xizmat:</b> {order['service']}\n"
        f"💬 <b>Xabar:</b> {order['message']}\n"
        f"🕒 <b>Vaqt:</b> {order['created_at']}"
    )
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    results = []

    for chat_id in ADMIN_CHAT_IDS:
        if not chat_id:
            continue
        try:
            resp = requests.post(
                url,
                json={"chat_id": chat_id, "text": text, "parse_mode": "HTML"},
                timeout=8,
            )
            results.append({"chat_id": chat_id, "ok": resp.ok, "status": resp.status_code})
        except Exception as exc:
            results.append({"chat_id": chat_id, "ok": False, "error": str(exc)})
    return results


@app.get("/")
def root():
    return {
        "brand": "Brand-Lite",
        "status": "online",
        "website": "https://brand-lite.vercel.app",
        "telegram_bot": "https://t.me/brand_lite_bot",
        "languages": list(DEFAULT_TRANSLATIONS.keys()),
        "recipients": ADMIN_CHAT_IDS,
    }


@app.get("/api/languages")
def get_languages():
    ensure_files()
    with open(TRANSLATIONS_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    return [
        {"code": code, "name": cfg["name"], "dir": cfg.get("dir", "ltr")}
        for code, cfg in data.items()
    ]


@app.get("/api/i18n/{lang}")
def get_translation(lang: str):
    ensure_files()
    with open(TRANSLATIONS_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    if lang not in data:
        raise HTTPException(status_code=404, detail="Til topilmadi")
    return data[lang]


@app.get("/api/projects")
def get_projects():
    ensure_files()
    with open(PORTFOLIO_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


@app.post("/api/order")
def create_order(order: Order):
    ensure_files()
    with open(ORDERS_FILE, "r", encoding="utf-8") as f:
        orders = json.load(f)

    new_order = order.model_dump()
    new_order["id"] = len(orders) + 1
    new_order["created_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    orders.append(new_order)

    with open(ORDERS_FILE, "w", encoding="utf-8") as f:
        json.dump(orders, f, ensure_ascii=False, indent=4)

    telegram_results = send_telegram_alerts(new_order)

    return {
        "success": True,
        "message": "Zakazingiz qabul qilindi! Tez orada bog'lanamiz.",
        "order": new_order,
        "telegram_results": telegram_results,
    }

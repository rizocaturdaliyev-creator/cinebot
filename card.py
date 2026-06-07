import db

LANG_FLAGS = {
    "uzbek": "🇺🇿", "o'zbek": "🇺🇿",
    "rus": "🇷🇺", "russian": "🇷🇺",
    "ingliz": "🇺🇸", "english": "🇺🇸",
    "turk": "🇹🇷", "turkish": "🇹🇷",
    "hind": "🇮🇳", "hindi": "🇮🇳",
    "koreya": "🇰🇷", "korean": "🇰🇷",
}

def lang_flag(lang: str) -> str:
    return LANG_FLAGS.get(lang.lower(), "🌐") if lang else ""

def star_bar(rating: float) -> str:
    if not rating:
        return "☆☆☆☆☆"
    full = int(round(rating))
    return "⭐" * full + "☆" * (5 - full)

def movie_card(m: dict, short=False) -> str:
    avg   = db.get_avg_rating(m)
    stars = star_bar(avg)
    rating_text = f"{stars} {avg}/5 ({m.get('rating_count',0)} baho)" if avg else f"{stars} Hali baholanmagan"

    part_line = ""
    if m.get("total_parts", 1) > 1:
        part_line = f"\n📂 <b>Qism:</b> {m['part']}/{m['total_parts']}"

    lang = m.get("lang", "")
    lang_line = f"\n🌐 <b>Til:</b> {lang_flag(lang)} {lang}" if lang else ""

    dur = m.get("duration", "")
    dur_line = f"\n⏱ <b>Davomiylik:</b> {dur}" if dur else ""

    if short:
        return (
            f"🎬 <b>{m['title']}</b>{part_line}\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━\n"
            f"📅 <b>Yil:</b> {m.get('year','—')}{lang_line}\n"
            f"🎭 <b>Janr:</b> {m.get('category','—')}\n"
            f"⭐ <b>Reyting:</b> {rating_text}\n"
            f"🔑 <b>Kod:</b> <code>{m['code']}</code>"
        )

    return (
        f"🎬 <b>{m['title']}</b>{part_line}\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"📅 <b>Yil:</b> {m.get('year','—')}{lang_line}{dur_line}\n"
        f"🎭 <b>Janr:</b> {m.get('category','—')}\n"
        f"👁 <b>Ko'rishlar:</b> {m.get('views',0):,}\n"
        f"⭐ <b>Reyting:</b> {rating_text}\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"📖 {m.get('description') or '<i>Tavsif qo'shilmagan</i>'}\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"🔑 <b>Kod:</b> <code>{m['code']}</code>"
    )

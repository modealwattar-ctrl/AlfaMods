from flask import Flask, render_template_string

app = Flask(__name__)

# قائمة المودات الـ 28 كاملة - فيك تضيف بعدها للـ 1000
mods_data = [
    {"id": 1, "name": "Actions&Stuff 1.9", "link": "https://ouo.io/T14HIR", "version": "1.21.0+", "desc": "مود الحركات الواقعية الأسطوري."},
    {"id": 2, "name": "Advanced Machines", "link": "https://ouo.io/n2EglQ", "version": "1.20+", "desc": "إضافة آلات متطورة ومصانع."},
    {"id": 3, "name": "Furniture Builder", "link": "https://ouo.io/59L5rr", "version": "1.20+", "desc": "بناء الأثاث وتزيين منزلك."},
    {"id": 4, "name": "Modern Military", "link": "https://ouo.io/ScR1lH", "version": "1.20+", "desc": "مود الأسلحة والمعدات العسكرية."},
    {"id": 5, "name": "Pro Builder", "link": "https://ouo.io/25T1Ab", "version": "1.20+", "desc": "أدوات مساعدة للبناء السريع."},
    {"id": 6, "name": "Super Cars 2.1", "link": "https://ouo.io/fRvZLC", "version": "1.21+", "desc": "مجموعة من السيارات الرياضية."},
    {"id": 7, "name": "مود قلوب الموبات", "link": "https://ouo.io/f6fYfn", "version": "1.20+", "desc": "رؤية عدد قلوب الوحوش."},
    {"id": 8, "name": "مود القوارب الحديثة", "link": "https://ouo.io/Wg54Vi", "version": "1.20+", "desc": "قوارب سريعة وحديثة."},
    {"id": 9, "name": "مود المتجر", "link": "https://ouo.io/FDcDIL", "version": "1.20+", "desc": "نظام بيع وشراء متكامل."},
    {"id": 10, "name": "مود النايت فجن", "link": "https://ouo.io/ShKlhh", "version": "1.20+", "desc": "الرؤية الليلية الواضحة."},
    {"id": 11, "name": "مود الهمر", "link": "https://ouo.io/u2KpskF", "version": "1.20+", "desc": "مطارق عملاقة للحفر السريع."},
    {"id": 12, "name": "مود الواي بوينت", "link": "https://ouo.io/KA9trt", "version": "1.20+", "desc": "وضع علامات على الخريطة."},
    {"id": 13, "name": "مود الانيميشن", "link": "https://ouo.io/dBRx48", "version": "1.20+", "desc": "تحسينات إضافية لحركة اللاعب."},
    {"id": 14, "name": "مود الاثاث القديم", "link": "https://ouo.io/A9782", "version": "1.20+", "desc": "أثاث كلاسيكي بنمط ماينكرافت."},
    {"id": 15, "name": "مود التخزين", "link": "https://ouo.io/p4pQMW", "version": "1.20+", "desc": "صناديق تخزين عملاقة."},
    {"id": 16, "name": "مود الجرافات", "link": "https://ouo.io/PPdmCP", "version": "1.20+", "desc": "آلات ثقيلة لجرف الأرض."},
    {"id": 17, "name": "مود الجزل", "link": "https://ouo.io/cv7DYd", "version": "1.20+", "desc": "نحت وتغيير أشكال البلوكات."},
    {"id": 18, "name": "مود الحقيبة", "link": "https://ouo.io/uoEO6g", "version": "1.20+", "desc": "حقائب ظهر لزيادة المساحة."},
    {"id": 19, "name": "مود الزومبي ديد زون", "link": "https://ouo.io/M4aK0ec", "version": "1.20+", "desc": "نجاة ضد الزومبي المرعب."},
    {"id": 20, "name": "مود الشوارع للجوال", "link": "https://ouo.io/4Kta8B", "version": "1.20+", "desc": "بناء طرق وشوارع واقعية."},
    {"id": 21, "name": "انيميشن القرويين", "link": "https://ouo.io/mu5xbw", "version": "1.20+", "desc": "حركات واقعية جداً للقرويين."},
    {"id": 22, "name": "إيزي ردستون", "link": "https://ouo.io/UF8E9Yx", "version": "1.20+", "desc": "قطع ردستون سهلة الاستخدام."},
    {"id": 23, "name": "مود بتاع كلو", "link": "https://ouo.io/N0pdZWu", "version": "1.20+", "desc": "إضافات متنوعة وشاملة."},
    {"id": 24, "name": "ميني ماب", "link": "https://ouo.io/Z61DRq", "version": "1.21+", "desc": "خريطة دقيقة في زاوية الشاشة."},
    {"id": 25, "name": "ايتم فريم مخفي", "link": "https://ouo.io/ExpUme", "version": "1.20+", "desc": "إطارات لوضع الأغراض مخفية."},
    {"id": 26, "name": "ايتمات واقعية", "link": "https://ouo.io/p8zVYu", "version": "1.20+", "desc": "جعل الأدوات المرمية واقعية."},
    {"id": 27, "name": "تلوت سريع", "link": "https://ouo.io/YGl8vtW", "version": "1.20+", "desc": "جمع الموارد بلمسة واحدة."},
    {"id": 28, "name": "ضربة جافا", "link": "https://ouo.io/Cs784", "version": "1.20+", "desc": "تأثير ضربة السيف من الحاسوب."}
    # لإضافة المود 29: {"id": 29, "name": "اسم المود", "link": "رابطه", "version": "1.21", "desc": "وصفه"},
]

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AlfaMods | 1000+ Mods</title>
    <style>
        :root {
            --bg: #0d1117;
            --card-bg: #161b22;
            --neon-green: #2eff7e;
            --glow: 0 0 15px #2eff7e, 0 0 30px #1a5c0a;
            --white: #f0f6fc;
        }
        body { background-color: var(--bg); color: var(--white); font-family: 'Segoe UI', sans-serif; margin: 0; padding: 15px; }
        .header { text-align: center; padding: 20px 0; border-bottom: 3px solid var(--neon-green); box-shadow: var(--glow); margin-bottom: 25px; border-radius: 0 0 20px 20px; }
        .header h1 { margin: 0; color: var(--neon-green); text-shadow: var(--glow); font-size: 2.2em; }
        .grid-container { display: grid; grid-template-columns: repeat(2, 1fr); gap: 12px; max-width: 900px; margin: 0 auto; }
        .mod-card { background: var(--card-bg); border: 1.5px solid #30363d; border-radius: 12px; overflow: hidden; transition: 0.3s; }
        .mod-card:hover { border-color: var(--neon-green); box-shadow: var(--glow); transform: translateY(-5px); }
        .thumb { width: 100%; height: 130px; object-fit: cover; }
        .info { padding: 10px; }
        .title { font-size: 0.9em; color: var(--neon-green); margin-bottom: 8px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
        .btn-row { display: flex; gap: 6px; }
        .btn { flex: 1; padding: 8px 2px; border-radius: 6px; font-size: 0.75em; text-align: center; text-decoration: none; font-weight: bold; cursor: pointer; border: none; }
        .dl-btn { background: var(--neon-green); color: #000; box-shadow: 0 0 8px var(--neon-green); }
        .dt-btn { background: transparent; border: 1.5px solid var(--neon-green); color: var(--neon-green); }
        .modal { display: none; position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.96); z-index: 9999; overflow-y: auto; }
        .modal-content { background: var(--card-bg); margin: 10% auto; padding: 20px; width: 85%; border-radius: 18px; border: 2px solid var(--neon-green); box-shadow: var(--glow); position: relative; }
        .gallery { display: flex; gap: 10px; overflow-x: auto; padding: 10px 0; margin-bottom: 15px; }
        .gallery img { height: 240px; border-radius: 10px; border: 1.5px solid var(--neon-green); flex-shrink: 0; }
        .close { position: absolute; top: 10px; left: 15px; font-size: 30px; color: var(--neon-green); cursor: pointer; }
    </style>
</head>
<body>
    <div class="header"><h1>AlfaMods</h1></div>
    <div class="grid-container">
        {% for mod in mods %}
        <div class="mod-card">
            <img src="/static/images/{{ mod.id }}_1.jpg" class="thumb" onerror="this.src='https://placehold.co/400x200/161b22/2eff7e?text=AlfaMods'">
            <div class="info">
                <h2 class="title">{{ mod.name }}</h2>
                <div class="btn-row">
                    <a href="{{ mod.link }}" class="btn dl-btn">تحميل</a>
                    <button onclick="openMod('{{ mod.id }}')" class="btn dt-btn">التفاصيل</button>
                </div>
            </div>
        </div>
        <div id="modal-{{ mod.id }}" class="modal">
            <div class="modal-content">
                <span class="close" onclick="closeMod('{{ mod.id }}')">&times;</span>
                <h2 style="color:var(--neon-green); margin-bottom:15px;">{{ mod.name }}</h2>
                <div class="gallery" id="gallery-{{ mod.id }}"></div>
                <p style="color:#ccc; font-size:0.9em;">{{ mod.desc }}</p>
                <a href="{{ mod.link }}" class="btn dl-btn" style="display:block; width:100%; margin-top:15px;">تنزيل الآن</a>
            </div>
        </div>
        {% endfor %}
    </div>
    <script>
        function openMod(id) {
            document.getElementById('modal-' + id).style.display = 'block';
            let gal = document.getElementById('gallery-' + id); gal.innerHTML = '';
            for (let i = 2; i <= 20; i++) {
                let img = new Image();
                img.src = '/static/images/' + id + '_' + i + '.jpg';
                img.onload = function() { gal.appendChild(img); };
            }
        }
        function closeMod(id) { document.getElementById('modal-' + id).style.display = 'none'; }
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE, mods=mods_data)

if __name__ == '__main__':
    app.run(debug=True, port=8080)

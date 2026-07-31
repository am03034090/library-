from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(title="CyberDev Library")

# محتوى الدروس والمكتبة بالتفصيل
courses = [
    {
        "id": 1,
        "title": "أساسيات Python وبناء الـ APIs", 
        "category": "تطوير البرمجيات", 
        "desc": "تعلم أساسيات البرمجة والتفكير المنطقي وبناء خدمات ويب متكاملة باستخدام FastAPI.",
        "content": "في هذا الدرس ستتعلم: Variables, Functions, Data Structures, ثم كيفية إنشاء أول REST API وإرجاع البيانات بصيغة JSON."
    },
    {
        "id": 2,
        "title": "أساسيات شبكات الحاسوب والبروتوكولات", 
        "category": "أساسيات التقنية", 
        "desc": "فهم عميق لمفاهيم Network Layers و TCP/IP و DNS وكيف تتواصل الأجهزة.",
        "content": "الشبكات هي أساس الأمن السيبراني. ستفهم كيف ينتقل الـ Packet عبر OSI Model، وكيف يترجم الـ DNS العناوين، وكيف تعمل بروتوكولات HTTP/HTTPS."
    },
    {
        "id": 3,
        "title": "دليل ثغرات OWASP Top 10", 
        "category": "أمن التطبيقات", 
        "desc": "شرح عملي لأشهر ثغرات الويب مثل SQL Injection و XSS وكيفية الحماية منها.",
        "content": "أمن التطبيقات (AppSec): ستتعلم كيف تستغل ثغرة SQL Injection للوصول لقواعد البيانات، وكيفية كتابة كود آمن (Parameterized Queries) للوقاية منها."
    },
    {
        "id": 4,
        "title": "مقدمة في اختبار الاختراق الأخلاقي", 
        "category": "اختبار الاختراق", 
        "desc": "خطوات جمع المعلومات (Reconnaissance)، فحص المنافذ، والتعامل مع البيئات المختبرية.",
        "content": "منهجية اختبار الاختراق: 1. Recon (Nmap) | 2. Vulnerability Assessment | 3. Exploitation | 4. Reporting. خطوات عملية لبدء أول اختراق أخلاقي آمن."
    }
]

@app.get("/", response_class=HTMLResponse)
def home_page():
    cards_html = ""
    for c in courses:
        cards_html += f"""
        <div class="card" onclick="showDetails('{c['title']}', '{c['content']}')">
            <span class="badge">{c['category']}</span>
            <h3>{c['title']}</h3>
            <p>{c['desc']}</p>
            <span class="read-more">اضغط لقراءة الدرس ←</span>
        </div>
        """

    html_content = f"""
    <!DOCTYPE html>
    <html lang="ar" dir="rtl">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>مكتبة الأمن السيبراني والتطوير</title>
        <style>
            body {{ font-family: system-ui, sans-serif; background: #0f172a; color: #f8fafc; padding: 40px 20px; text-align: center; margin: 0; }}
            h1 {{ color: #38bdf8; font-size: 28px; margin-bottom: 8px; }}
            p.subtitle {{ color: #94a3b8; margin-bottom: 35px; font-size: 15px; }}
            .container {{ display: flex; flex-wrap: wrap; gap: 20px; justify-content: center; max-width: 1000px; margin: 0 auto; }}
            .card {{ background: #1e293b; padding: 20px; border-radius: 12px; border: 1px solid #334155; width: 260px; text-align: right; display: flex; flex-direction: column; justify-content: space-between; cursor: pointer; transition: 0.2s; }}
            .card:hover {{ border-color: #38bdf8; transform: translateY(-3px); }}
            .card h3 {{ color: #f1f5f9; margin: 12px 0 8px 0; font-size: 18px; }}
            .card p {{ color: #cbd5e1; font-size: 13px; line-height: 1.6; margin: 0; }}
            .badge {{ background: #0284c7; color: #fff; padding: 4px 10px; border-radius: 6px; font-size: 11px; align-self: flex-start; font-weight: bold; }}
            .read-more {{ color: #38bdf8; font-size: 12px; margin-top: 15px; font-weight: bold; }}
            
            /* نافذة عرض الدرس (Modal) */
            .modal {{ display: none; position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.8); justify-content: center; align-items: center; }}
            .modal-content {{ background: #1e293b; padding: 30px; border-radius: 12px; max-width: 500px; text-align: right; border: 1px solid #38bdf8; position: relative; }}
            .close-btn {{ position: absolute; top: 10px; left: 15px; background: #ef4444; color: white; border: none; padding: 5px 10px; border-radius: 5px; cursor: pointer; }}
        </style>
    </head>
    <body>
        <h1>🛡️ مكتبة تعلم البرمجة والأمن السيبراني</h1>
        <p class="subtitle">منصة مبسطة وسريعة لتعلم تطوير البرمجيات، أمن التطبيقات، واختبار الاختراق</p>
        
        <div class="container">
            {cards_html}
        </div>

        <!-- نافذة عرض التفاصيل -->
        <div id="lessonModal" class="modal">
            <div class="modal-content">
                <button class="close-btn" onclick="closeModal()">إغلاق ✕</button>
                <h2 id="modalTitle" style="color:#38bdf8;"></h2>
                <hr style="border-color:#334155;">
                <p id="modalContent" style="line-height:1.8; color:#e2e8f0;"></p>
            </div>
        </div>

        <script>
            function showDetails(title, content) {{
                document.getElementById('modalTitle').innerText = title;
                document.getElementById('modalContent').innerText = content;
                document.getElementById('lessonModal').style.display = 'flex';
            }}
            function closeModal() {{
                document.getElementById('lessonModal').style.display = 'none';
            }}
        </script>
    </body>
    </html>
    """
    return html_content
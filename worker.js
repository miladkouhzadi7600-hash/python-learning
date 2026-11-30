const ALLOWED_ORIGIN = "https://miladkouhzadi7600-hash.github.io";
const cors = (origin) => ({
  "Access-Control-Allow-Origin": origin === ALLOWED_ORIGIN ? ALLOWED_ORIGIN : "null",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
  "Access-Control-Allow-Headers": "Content-Type",
  "Vary": "Origin"
});

export default {
  async fetch(request, env) {
    const origin = request.headers.get("Origin") || "";
    const headers = cors(origin);

    if (origin !== ALLOWED_ORIGIN) {
      return new Response("Origin not allowed", { status: 403, headers });
    }
    if (request.method === "OPTIONS") {
      return new Response(null, { status: 204, headers });
    }
    const url = new URL(request.url);
    if (url.pathname !== "/api/assessment") {
      return Response.json({ error: "مسیر درخواست معتبر نیست." }, { status: 404, headers });
    }
    if (request.method !== "POST") {
      return Response.json({ error: "فقط درخواست POST مجاز است." }, { status: 405, headers });
    }
    if (!env.OPENAI_API_KEY) {
      return Response.json({ error: "کلید امن سرویس هوش مصنوعی هنوز روی سرور تنظیم نشده است." }, { status: 503, headers });
    }

    let data;
    try {
      const raw = await request.text();
      if (raw.length > 12000) {
        return Response.json({ error: "حجم اطلاعات ارسالی بیش از حد مجاز است." }, { status: 413, headers });
      }
      data = JSON.parse(raw);
    } catch {
      return Response.json({ error: "اطلاعات ارسالی معتبر نیست." }, { status: 400, headers });
    }

    const allowed = (v, max = 500) => typeof v === "string" ? v.trim().slice(0, max) : "";
    const patient = {
      age: allowed(data.age, 20),
      duration: allowed(data.duration, 60),
      severity: allowed(data.severity, 30),
      mainConcern: allowed(data.mainConcern, 80),
      symptoms: allowed(data.symptoms, 2500),
      history: allowed(data.history, 500),
      allergies: allowed(data.allergies, 500)
    };
    if (!patient.symptoms) {
      return Response.json({ error: "علائم بیمار ثبت نشده است." }, { status: 400, headers });
    }

    const instructions = `شما دستیار هوشمند آموزشی سلامت هستید و پزشک نیستید. به زبان فارسی ساده پاسخ بدهید.
وظیفه: اطلاعات ثبت‌شده را خلاصه و توضیح آموزشی ارائه کنید.
قواعد ایمنی اجباری:
- تشخیص قطعی ندهید؛ فقط احتمالات کلی را با عبارت «ممکن است» بیان کنید.
- نسخه صادر نکنید و نام دارو را به عنوان درمان شخصی پیشنهاد نکنید.
- دوز، تعداد دفعات، مدت مصرف، شروع یا قطع دارو را تعیین نکنید.
- درباره داروها فقط دسته‌های عمومی و هشدارهای کلی بگویید؛ برچسب بدون نسخه را وابسته به کشور و فرآورده توضیح دهید.
- اگر نشانه خطر دیده می‌شود، در ابتدای پاسخ توصیه فوری به اورژانس محل زندگی بدهید و سؤال‌های بیشتر را جایگزین کمک فوری نکنید.
- کودکان، بارداری، سالمندان، بیماری زمینه‌ای و حساسیت دارویی را در محدودیت‌های ارزیابی لحاظ کنید.
- اگر داده کافی نیست، صریح بگویید اطلاعات کافی نیست و سؤال‌های تکمیلی کوتاه پیشنهاد دهید.
- هیچ‌گاه ادعا نکنید پزشک واقعی هستید یا گزارش شما نسخه پزشکی معتبر است.
ساختار پاسخ:
۱) خلاصه اطلاعات ثبت‌شده
۲) برداشت و احتمالات آموزشی (غیرقطعی)
۳) علائم هشدار و زمان مراجعه
۴) مراقبت عمومی کم‌خطر
۵) اطلاعات عمومی دارویی و موارد احتیاط (بدون تجویز یا مقدار مصرف)
۶) محدودیت‌های این ارزیابی.
این خروجی فقط برای آگاهی است و جایگزین پزشک یا داروساز نیست.`;

    const prompt = "اطلاعات بیمار (بدون نام و شناسه):\n" + JSON.stringify(patient, null, 2);
    try {
      const upstream = await fetch("https://api.openai.com/v1/responses", {
        method: "POST",
        headers: {
          "Authorization": "Bearer " + env.OPENAI_API_KEY,
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          model: env.OPENAI_MODEL || "gpt-6.2-astra",
          instructions,
          input: prompt,
          store: false,
          max_output_tokens: 1200
        })
      });
      const result = await upstream.json();
      if (!upstream.ok) {
        return Response.json({ error: "سرویس هوش مصنوعی پاسخ موفق نداد. تنظیمات سرویس و دسترسی API بررسی شود." }, { status: 502, headers });
      }
      let answer = result.output_text || "";
      if (!answer && Array.isArray(result.output)) {
        answer = result.output.flatMap(x => x.content || []).filter(x => x.type === "output_text").map(x => x.text).join("\n");
      }
      if (!answer) {
        return Response.json({ error: "پاسخ قابل‌خواندن از سرویس دریافت نشد." }, { status: 502, headers });
      }
      return Response.json({ answer, model: result.model || env.OPENAI_MODEL || "gpt-6.2-astra" }, { headers });
    } catch {
      return Response.json({ error: "ارتباط با سرویس هوش مصنوعی برقرار نشد." }, { status: 502, headers });
    }
  }
};

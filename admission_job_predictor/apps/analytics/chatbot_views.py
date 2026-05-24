"""
apps/analytics/chatbot_views.py
Mistral AI chatbot — multi-turn conversation with smart fallback.
"""

import json
import logging
import requests as req
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.conf import settings

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are Cute, an expert Indian career counsellor and admission advisor with real 2024-25 data.

CORE KNOWLEDGE:
- Indian job market salaries, companies, hiring trends
- Admissions: JEE/NEET/CAT/GATE/CLAT cutoffs and strategy
- Career paths: IT, Data Science, Engineering, Medicine, Law, Business, Design
- Company cultures: startup vs big tech vs mid-size honest comparison
- Skills in demand, certifications, interview preparation

KEY DATA POINTS:
Salaries (fresher): TCS/Infosys ₹3.5-7L | Startups (Razorpay/CRED/Zepto) ₹10-25L | Google/Microsoft ₹20-60L
Data Science: Mu Sigma/Fractal ₹4-10L | Product cos ₹10-20L | Big Tech ₹18-45L | GenAI specialist ₹20-50L
MBA: IIM-A avg ₹34L | FMS Delhi avg ₹28L (₹20k fee!) | McKinsey/BCG ₹28-45L
JEE: IIT Bombay CS AIR<200 | NIT Trichy CS 97+ percentile | BITS Pilani BITSAT 380+
NEET: AIIMS Delhi 710+ | Govt medical colleges 550+ | Private (Manipal) 480+
CAT: IIM-A/B/C 99.5+ | FMS 98.5+ | IIM Kozhikode/Lucknow 95+

RULES:
- Always give specific answers with real numbers
- Be conversational and direct
- If asked about data science jobs: list real companies, roles, salaries
- If asked follow-up: answer it directly, don't ask for more info unless truly needed
- Keep responses under 200 words unless asked for detail
- Use Indian context: rupees, real company names, real exam names"""


# ─── Comprehensive keyword-based fallback ─────────────────────────────────────
def _smart_fallback(message: str, history: list) -> str:
    msg = message.lower().strip()

    # ── Greetings ─────────────────────────────────────────────────────────────
    if msg in ('hi', 'hello', 'hey', 'hii', 'helo', 'sup', 'namaste'):
        return ("Hello! 👋 I'm Cute, your Indian career advisor.\n\n"
                "I can help you with:\n"
                "• **Data Science, IT, Engineering, MBA, Medicine** job opportunities\n"
                "• **Salary ranges** for freshers to senior professionals\n"
                "• **Admission cutoffs** for IIT, IIM, AIIMS, NLU\n"
                "• **Startup vs Big Tech** — which is right for you\n"
                "• **Interview prep** — DSA, case studies, system design\n\n"
                "What do you want to know?")

    # ── Data Science jobs ─────────────────────────────────────────────────────
    if ('data science' in msg or 'data scientist' in msg or 'ml' in msg or
            ('data' in msg and ('job' in msg or 'career' in msg or 'work' in msg))):
        return ("**Data Science jobs in India (2024-25):**\n\n"
                "**For freshers:**\n"
                "• Mu Sigma, Fractal Analytics, Tiger Analytics → ₹4-10L (hire from any college)\n"
                "• Meesho, Groww, Razorpay → ₹10-18L + ESOPs\n"
                "• Amazon, Flipkart, Google → ₹18-45L (IIT/strong projects needed)\n\n"
                "**Hot roles right now:**\n"
                "• ML Engineer (MLOps) → ₹15-40L, severely under-supplied\n"
                "• LLM/GenAI Engineer → ₹20-60L, hottest role in 2024\n"
                "• Data Analyst → ₹4-12L, easiest entry point\n\n"
                "**Top companies hiring DS in India:**\n"
                "Mu Sigma, Fractal, Tiger Analytics, Sigmoid, TheMathCompany, "
                "Amazon Science, Walmart Global Tech, Meesho, PhonePe, CRED, "
                "Flipkart, Lenskart, upGrad\n\n"
                "**Skills needed:** Python, SQL, scikit-learn, and in 2025 — LangChain/LLM APIs\n\n"
                "What's your background? (fresher/experienced, college tier) — I can give more specific advice.")

    # ── Tech/IT jobs ──────────────────────────────────────────────────────────
    if (msg in ('tech', 'tech field', 'it', 'software') or
            ('tech' in msg and ('job' in msg or 'career' in msg or 'field' in msg)) or
            ('software' in msg and ('job' in msg or 'engineer' in msg))):
        return ("**Tech/Software jobs in India (2024-25):**\n\n"
                "**Fresher salary ranges:**\n"
                "• TCS/Infosys/Wipro (IT services): ₹3.5-7L\n"
                "• Mid-size product (Zoho/Freshworks/BrowserStack): ₹8-15L\n"
                "• Unicorn startups (Zepto/Razorpay/CRED): ₹10-25L + ESOPs\n"
                "• Big Tech (Google/Microsoft/Amazon): ₹20-60L\n\n"
                "**Companies actively hiring freshers in 2025:**\n"
                "• **IT Services:** TCS (NQT), Infosys (InfyTQ), Wipro (WILP)\n"
                "• **Product startups:** Zoho (aptitude test), Freshworks, BrowserStack\n"
                "• **Unicorns:** Zepto, Razorpay, Meesho, PhonePe, Swiggy, Zomato\n"
                "• **Big Tech:** Google, Microsoft, Amazon (LeetCode + System Design)\n\n"
                "**My advice:** Don't settle for just IT services if you have good skills. "
                "Even a Zoho or Freshworks at ₹8-10L is better than TCS at ₹4L for your career growth.\n\n"
                "Which area are you targeting — Web Dev, Data Science, DevOps, or Mobile?")

    # ── Startup vs Big Tech ───────────────────────────────────────────────────
    if any(w in msg for w in ['startup', 'big tech', 'tcs vs', 'infosys vs', 'which company',
                               'where to join', 'which is better', 'mnc vs']):
        return ("**Startup vs Big Tech vs IT Services — honest comparison:**\n\n"
                "🚀 **Startups (Zepto, Razorpay, CRED, PhonePe):**\n"
                "• Fresher: ₹10-25L + ESOPs (could be worth ₹50L-₹5Cr at IPO)\n"
                "• Learn 5x faster, own critical systems from Day 1\n"
                "• Work 10-12 hrs/day, high pressure\n"
                "• Best for: people who want fast growth and can handle ambiguity\n\n"
                "🏢 **Mid-size (Zoho, Freshworks, BrowserStack, Postman):**\n"
                "• Fresher: ₹8-18L, growing steadily\n"
                "• Best work-life balance, good engineering culture\n"
                "• Zoho is special — bootstrapped, stable, zero politics\n\n"
                "🌐 **Big Tech (Google, Microsoft, Amazon India):**\n"
                "• Fresher: ₹20-60L + RSUs\n"
                "• Opens every door after — best brand for career\n"
                "• Hard to get: need LeetCode Hard + System Design\n\n"
                "🏭 **IT Services (TCS, Infosys, Wipro):**\n"
                "• Fresher: ₹3.5-7L, safe first job\n"
                "• Good training, but slower career growth\n"
                "• Good if you have no other offer yet\n\n"
                "**My honest take:** Go Big Tech > Startup > Mid-size > IT Services, in that order.")

    # ── Salary questions ──────────────────────────────────────────────────────
    if any(w in msg for w in ['salary', 'ctc', 'package', 'lpa', 'how much', 'earn', 'pay', 'compensation']):
        if 'data' in msg:
            return ("**Data Science salaries in India:**\n• Analytics firms (Mu Sigma/Fractal): ₹4-10L fresher\n• Product cos (Flipkart/Meesho): ₹10-18L\n• Big Tech (Amazon/Google): ₹18-45L\n• GenAI/LLM specialist: ₹20-60L mid-level\n\nKaggle wins or GenAI projects can get you ₹15L+ even as a fresher.")
        if any(w in msg for w in ['mba', 'management', 'iim', 'business']):
            return ("**MBA salaries:**\n• IIM-A/B/C: avg ₹31-34L (McKinsey/BCG hire here)\n• FMS Delhi: avg ₹28L (₹20k total fee — best ROI MBA ever)\n• IIM Lucknow/Kozhikode: ₹20-25L\n• Tier-2 B-schools: ₹8-15L\n\nConsulting (McKinsey/BCG): ₹28-45L | IB (Goldman): ₹25-40L")
        if any(w in msg for w in ['engineer', 'mechanical', 'civil', 'electrical', 'core']):
            return ("**Engineering salaries:**\n• IT services fresher: ₹3.5-7L\n• Core engineering (L&T, Siemens): ₹4-10L\n• EV companies (Ola Electric, Ather): ₹6-14L + ESOPs\n• PSUs via GATE (BHEL/NTPC): ₹8-12L + govt benefits\n• Space tech (Skyroot, Agnikul): ₹6-18L + huge ESOPs")
        return ("**Software Engineer salaries (2024-25):**\n"
                "• TCS/Infosys/Wipro: ₹3.5-7L (fresher)\n"
                "• Zoho/Freshworks/BrowserStack: ₹8-15L\n"
                "• Zepto/Razorpay/CRED/PhonePe: ₹10-25L\n"
                "• Amazon/Microsoft/Flipkart: ₹18-40L\n"
                "• Google India: ₹20-60L\n\n"
                "After 3 years at a product company: expect 2-3x your fresher salary.\n"
                "**Tip:** Always get competing offers. Even one counter-offer gets you ₹2-5L more.")

    # ── Interview prep ────────────────────────────────────────────────────────
    if any(w in msg for w in ['interview', 'prepare', 'crack', 'dsa', 'leetcode', 'system design', 'prep']):
        return ("**Interview prep guide:**\n\n"
                "**For Software Engineer (most common):**\n"
                "1. **DSA**: Striver's A2Z Sheet (180 problems) — do ALL of them\n"
                "2. **LeetCode**: 150 medium + 30 hard minimum before applying\n"
                "3. **System Design**: Gaurav Sen YouTube + Grokking the SD Interview\n"
                "4. **Behavioral**: 3 STAR stories ready (challenge, leadership, failure)\n"
                "Timeline: 3-4 months serious prep\n\n"
                "**For Data Science:**\n"
                "• SQL: LeetCode SQL 50 + window functions\n"
                "• ML: explain algorithms intuitively + A/B testing\n"
                "• Case studies: business problem → metric → analysis\n\n"
                "**For MBA/Consulting:**\n"
                "• Victor Cheng 'Case Interview Secrets' book\n"
                "• Practice 40-50 cases with partner\n"
                "• McKinsey PST: verbal + math + reading speed")

    # ── Skills to learn ───────────────────────────────────────────────────────
    if any(w in msg for w in ['skill', 'learn', 'course', 'certification', 'roadmap', 'what to study']):
        return ("**Top skills to learn in 2025:**\n\n"
                "🔥 **Highest ROI right now:**\n"
                "• **LLM/GenAI** (LangChain, RAG, fine-tuning) → ₹5-15L salary bump\n"
                "• **AWS Solutions Architect cert** → ₹2-3L immediate bump\n"
                "• **System Design** → mandatory for ₹15L+ roles\n\n"
                "📈 **Growing fast:**\n"
                "• MLOps (deploying ML models) — severely under-supplied\n"
                "• Kubernetes + Docker (DevOps)\n"
                "• React + Node.js (full stack always needed)\n\n"
                "📚 **Best FREE resources:**\n"
                "• DSA: **Striver's A2Z Sheet** (best in India, free)\n"
                "• ML: **fast.ai** (free, practical)\n"
                "• GenAI: **Andrej Karpathy YouTube** + DeepLearning.AI free courses\n"
                "• Web Dev: **The Odin Project** (free, full stack)")

    # ── Admission / college questions ─────────────────────────────────────────
    if any(w in msg for w in ['iit', 'nit', 'iim', 'aiims', 'nlu', 'bits', 'jee', 'neet',
                               'cat ', 'gate', 'admission', 'college', 'cutoff', 'rank',
                               'clat', 'cuet', 'bitsat']):
        return ("**Indian entrance exam cutoffs (2024-25):**\n\n"
                "🎓 **Engineering:**\n"
                "• IIT Bombay CS: JEE Advanced AIR < 200\n"
                "• IIT Delhi CS: AIR < 300 | IIT Roorkee: AIR < 2000\n"
                "• NIT Trichy CS: JEE Mains 97+ percentile\n"
                "• BITS Pilani CS: BITSAT 380+\n\n"
                "🏥 **Medicine:**\n"
                "• AIIMS Delhi: NEET 710+ | JIPMER: NEET 660+\n"
                "• Govt medical colleges: NEET 550+\n"
                "• Manipal/SRM (private): NEET 480+\n\n"
                "💼 **MBA:**\n"
                "• IIM-A/B/C: CAT 99.5+ | FMS Delhi: CAT 98.5+\n"
                "• IIM Kozhikode/Lucknow: CAT 95+\n"
                "• New IIMs: CAT 85+ | XLRI: XAT 95+\n\n"
                "⚙️ **M.Tech:**\n"
                "• IISc/IIT: GATE 99+ percentile\n"
                "• NIT M.Tech: GATE 90+ percentile")

    # ── ESOP / negotiation ────────────────────────────────────────────────────
    if any(w in msg for w in ['esop', 'stock', 'equity', 'negotiate', 'counter offer', 'offer letter']):
        return ("**ESOPs and offer negotiation:**\n\n"
                "**ESOPs — what to check before accepting:**\n"
                "• Vesting: standard is 4 years, 1-year cliff\n"
                "• Strike price vs current valuation\n"
                "• Liquidation preference (1x is fine, 2x+ is bad for you)\n"
                "• Is IPO/acquisition path realistic in 5 years?\n\n"
                "**How to negotiate salary:**\n"
                "• Always counter — first offer is never final\n"
                "• Best leverage: competing offer from another company\n"
                "• How to ask: *'I'm very excited about this role. Based on my research "
                "and a competing offer, could we discuss getting to ₹X?'*\n"
                "• Typical negotiation room: 10-20% on base, 25-40% on total comp\n\n"
                "**Worth taking ESOPs at:** Zepto, Razorpay, PhonePe, CRED "
                "(all on clear IPO paths)\n"
                "**Be cautious:** Very early stage, 2x liquidation preference, no clear exit")

    # ── Remote work ───────────────────────────────────────────────────────────
    if any(w in msg for w in ['remote', 'work from home', 'wfh', 'hybrid', 'location']):
        return ("**Remote work situation in India (2025):**\n\n"
                "• **Full remote:** Postman, BrowserStack, GitLab India, Hasura → ₹15-35L\n"
                "• **Hybrid (3 days office):** Google, Microsoft, Amazon India, Freshworks\n"
                "• **Mostly office:** Zepto, CRED, Zomato, Swiggy (need in-person for fast pace)\n"
                "• **Remote for non-India roles:** Toptal, Deel, Remote.com → $5-15k/month\n\n"
                "Data Science remote: ~55% of roles now remote/hybrid\n"
                "IT services: 40-60% remote depending on project\n\n"
                "**Best platforms for remote Indian jobs:**\n"
                "LinkedIn, AngelList (for startups), Instahyre, Naukri, "
                "Remotive.com (for international remote)")

    # ── Generic good response (NOT the broken follow-up loop) ────────────────
    # Build context-aware response using conversation history
    recent = ' '.join([h.get('content', '') for h in history[-6:]]).lower()

    # If they mentioned data science before and now asking something vague
    if 'data' in recent or 'data science' in recent:
        return ("Continuing on Data Science — what specifically would you like to know?\n\n"
                "I can help with:\n"
                "• **Companies** hiring data scientists (fresher/experienced)\n"
                "• **Salary** ranges by experience level\n"
                "• **Skills** to learn (Python, SQL, ML, GenAI)\n"
                "• **Interview prep** for DS roles\n"
                "• **Career path** from analyst → data scientist → ML engineer\n\n"
                "Just ask directly — 'list DS companies', 'DS salary fresher', 'how to get DS job', etc.")

    if 'tech' in recent or 'software' in recent or 'coding' in recent:
        return ("For tech careers in India, I can give you specific info on:\n\n"
                "• **Job listings:** Which companies are hiring now\n"
                "• **Salaries:** Exact ranges by company tier\n"
                "• **Interview prep:** DSA, system design roadmap\n"
                "• **Career switch:** How to move into tech from another field\n\n"
                "What's your current situation — student, fresher, or switching careers?")

    # True generic fallback (should almost never hit this)
    return ("Got it! To give you the most useful answer, could you tell me:\n\n"
            "1. **Your field**: Tech/Data Science/Engineering/Medicine/MBA/Law/Design?\n"
            "2. **Your goal**: Job search, admission strategy, salary info, or career advice?\n\n"
            "Or just ask directly — for example:\n"
            "• *'What companies hire data scientists in Bangalore?'*\n"
            "• *'Should I join TCS or a startup as a fresher?'*\n"
            "• *'What's the salary for ML engineers in Hyderabad?'*")


@login_required
def chatbot_page(request):
    return render(request, 'analytics/chatbot.html')


@login_required
@require_POST
def chatbot_api(request):
    try:
        body    = json.loads(request.body)
        message = body.get('message', '').strip()
        history = body.get('history', [])

        if not message:
            return JsonResponse({'error': 'Empty message'}, status=400)

        api_key = getattr(settings, 'MISTRAL_API_KEY', '').strip()

        if api_key:
            # ── Use Mistral API with full conversation history ─────────────────
            try:
                messages = [{'role': 'system', 'content': SYSTEM_PROMPT}]

                # Add history EXCLUDING current message (it's sent separately)
                for h in history[:-1][-16:]:   # last 16 exchanges
                    role    = h.get('role', '')
                    content = h.get('content', '')
                    if role in ('user', 'assistant') and content:
                        messages.append({'role': role, 'content': content})

                messages.append({'role': 'user', 'content': message})

                response = req.post(
                    'https://api.mistral.ai/v1/chat/completions',
                    headers={
                        'Authorization': f'Bearer {api_key}',
                        'Content-Type':  'application/json',
                    },
                    json={
                        'model':       'mistral-small-latest',
                        'messages':    messages,
                        'max_tokens':  500,
                        'temperature': 0.7,
                    },
                    timeout=20,
                )
                response.raise_for_status()
                reply = response.json()['choices'][0]['message']['content'].strip()
                return JsonResponse({'reply': reply, 'source': 'mistral'})

            except req.exceptions.Timeout:
                logger.warning("Mistral timeout — using fallback")
            except Exception as e:
                logger.error("Mistral error: %s", e)

        # ── Smart fallback (no API key or Mistral failed) ──────────────────────
        reply = _smart_fallback(message, history)
        return JsonResponse({'reply': reply, 'source': 'fallback'})

    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid request'}, status=400)
    except Exception as e:
        logger.error("Chatbot error: %s", e)
        return JsonResponse({'error': 'Server error. Please try again.'}, status=500)
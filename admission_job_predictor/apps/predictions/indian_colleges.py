"""
apps/predictions/indian_colleges.py
Real Indian college data mapped to score/rank ranges.
Shows colleges the student CAN get into — not just top ones.
Covers all major fields across all score ranges.
"""

# ─── Structure ────────────────────────────────────────────────────────────────
# Each entry: { name, location, type, min_score, max_score, fee_lpa,
#               avg_package, ranking, speciality, note }
# min_score = minimum entrance score/percentile to have a realistic chance
# max_score = typical score of students who get in at this college

COLLEGES = {

    # ══════════════════════════════════════════════════════════════════════════
    # ENGINEERING / COMPUTER SCIENCE
    # ══════════════════════════════════════════════════════════════════════════
    "engineering": [

        # ── Tier 1: Score 95–100 ──────────────────────────────────────────────
        {"name": "IIT Bombay", "location": "Mumbai, Maharashtra", "type": "Government (IIT)",
         "min_score": 97, "max_score": 100, "fee_lpa": 2.3, "avg_package": 28,
         "ranking": "NIRF #3", "speciality": "CSE, EE, Mechanical top ranked",
         "note": "JEE Advanced AIR < 200 for CS. Best placement record among all IITs."},

        {"name": "IIT Delhi", "location": "New Delhi", "type": "Government (IIT)",
         "min_score": 97, "max_score": 100, "fee_lpa": 2.2, "avg_package": 25,
         "ranking": "NIRF #2", "speciality": "CS, EE, Chemical, Civil",
         "note": "JEE Advanced AIR < 300 for CS. Strong industry connections in Delhi NCR."},

        {"name": "IIT Madras", "location": "Chennai, Tamil Nadu", "type": "Government (IIT)",
         "min_score": 97, "max_score": 100, "fee_lpa": 2.1, "avg_package": 22,
         "ranking": "NIRF #1", "speciality": "Research, Ocean Engineering, CS",
         "note": "Ranked #1 by NIRF 5 years in a row. Strong research culture."},

        {"name": "IIT Kharagpur", "location": "Kharagpur, West Bengal", "type": "Government (IIT)",
         "min_score": 96, "max_score": 100, "fee_lpa": 2.1, "avg_package": 20,
         "ranking": "NIRF #5", "speciality": "Oldest IIT, Mining, Metallurgy, CS",
         "note": "Largest IIT campus. Diverse engineering branches."},

        {"name": "IIT Kanpur", "location": "Kanpur, Uttar Pradesh", "type": "Government (IIT)",
         "min_score": 96, "max_score": 100, "fee_lpa": 2.2, "avg_package": 22,
         "ranking": "NIRF #4", "speciality": "Aerospace, CS, Physics",
         "note": "Known for strong academics and research output."},

        {"name": "IIT Roorkee", "location": "Roorkee, Uttarakhand", "type": "Government (IIT)",
         "min_score": 95, "max_score": 99, "fee_lpa": 2.1, "avg_package": 18,
         "ranking": "NIRF #7", "speciality": "Civil, Architecture, Electrical",
         "note": "Oldest technical institution in Asia. Strong civil engineering."},

        {"name": "IIT Guwahati", "location": "Guwahati, Assam", "type": "Government (IIT)",
         "min_score": 94, "max_score": 98, "fee_lpa": 2.1, "avg_package": 16,
         "ranking": "NIRF #8", "speciality": "Design, Biotech, CS",
         "note": "Good placements, growing research. Gateway to Northeast India."},

        {"name": "BITS Pilani (Pilani Campus)", "location": "Pilani, Rajasthan", "type": "Deemed Private",
         "min_score": 94, "max_score": 99, "fee_lpa": 5.5, "avg_package": 20,
         "ranking": "NIRF #26", "speciality": "Dual degree, Practice School internships",
         "note": "BITSAT 380+. Practice School is India's best internship program."},

        {"name": "IIIT Hyderabad", "location": "Hyderabad, Telangana", "type": "Government (IIIT)",
         "min_score": 93, "max_score": 98, "fee_lpa": 3.2, "avg_package": 22,
         "ranking": "Top 25 Engineering", "speciality": "CS, AI, Computational Linguistics",
         "note": "Best IIIT for CS/AI. Research-focused with strong industry ties."},

        # ── Tier 2: Score 85–95 ──────────────────────────────────────────────
        {"name": "NIT Trichy", "location": "Tiruchirappalli, Tamil Nadu", "type": "Government (NIT)",
         "min_score": 87, "max_score": 95, "fee_lpa": 1.5, "avg_package": 12,
         "ranking": "NIRF #9", "speciality": "CS, ECE, Mechanical",
         "note": "Top NIT. JEE Mains 97+ percentile for CS. Very good placements."},

        {"name": "NIT Warangal", "location": "Warangal, Telangana", "type": "Government (NIT)",
         "min_score": 86, "max_score": 94, "fee_lpa": 1.4, "avg_package": 11,
         "ranking": "NIRF #14", "speciality": "ECE, CS, Mechanical",
         "note": "One of the oldest NITs. Strong alumni network in Hyderabad IT sector."},

        {"name": "NIT Surathkal", "location": "Mangalore, Karnataka", "type": "Government (NIT)",
         "min_score": 85, "max_score": 93, "fee_lpa": 1.4, "avg_package": 11,
         "ranking": "NIRF #16", "speciality": "CS, ECE, Mining",
         "note": "Good placement in Bangalore tech companies. Beautiful coastal campus."},

        {"name": "BITS Pilani (Goa Campus)", "location": "Goa", "type": "Deemed Private",
         "min_score": 88, "max_score": 95, "fee_lpa": 5.2, "avg_package": 18,
         "ranking": "Top 30", "speciality": "CS, EE, Mechanical",
         "note": "BITSAT 360+. Same curriculum as Pilani. Great campus life."},

        {"name": "VIT Vellore", "location": "Vellore, Tamil Nadu", "type": "Deemed Private",
         "min_score": 75, "max_score": 92, "fee_lpa": 3.5, "avg_package": 8,
         "ranking": "NIRF #11", "speciality": "CS, ECE, BioTech",
         "note": "VITEEE exam. Largest private technical university. 600+ recruiters visit."},

        {"name": "IIIT Delhi", "location": "New Delhi", "type": "Government (IIIT)",
         "min_score": 88, "max_score": 96, "fee_lpa": 3.0, "avg_package": 18,
         "ranking": "Top 20 CS", "speciality": "CS, ECE, CB (Comp Biology)",
         "note": "Strong CS focus. Good placements in Delhi NCR tech sector."},

        {"name": "Thapar Institute", "location": "Patiala, Punjab", "type": "Deemed Private",
         "min_score": 78, "max_score": 90, "fee_lpa": 4.2, "avg_package": 9,
         "ranking": "NIRF #41", "speciality": "CS, ECE, Chemical",
         "note": "Good mid-tier option. Strong alumni in software companies."},

        {"name": "SRM Institute (Chennai)", "location": "Kattankulathur, Tamil Nadu", "type": "Deemed Private",
         "min_score": 65, "max_score": 85, "fee_lpa": 3.8, "avg_package": 6,
         "ranking": "NIRF #37", "speciality": "CS, ECE, Mechanical",
         "note": "SRMJEE exam. Large campus with good infrastructure."},

        # ── Tier 3: Score 70–85 ──────────────────────────────────────────────
        {"name": "NIT Raipur", "location": "Raipur, Chhattisgarh", "type": "Government (NIT)",
         "min_score": 75, "max_score": 87, "fee_lpa": 1.4, "avg_package": 7,
         "ranking": "NIRF #51–75", "speciality": "CS, Mechanical, Electrical",
         "note": "JEE Mains 90+ percentile. Affordable government NIT."},

        {"name": "NIT Patna", "location": "Patna, Bihar", "type": "Government (NIT)",
         "min_score": 73, "max_score": 85, "fee_lpa": 1.4, "avg_package": 6,
         "ranking": "NIRF #51–75", "speciality": "CS, ECE, Civil",
         "note": "Good government institution. Improving placements year on year."},

        {"name": "Manipal Institute of Technology", "location": "Manipal, Karnataka", "type": "Deemed Private",
         "min_score": 72, "max_score": 88, "fee_lpa": 4.5, "avg_package": 7,
         "ranking": "NIRF #47", "speciality": "CS, ECE, Mechanical",
         "note": "MET exam. Good infrastructure. Strong alumni network."},

        {"name": "KIIT University", "location": "Bhubaneswar, Odisha", "type": "Deemed Private",
         "min_score": 65, "max_score": 82, "fee_lpa": 3.8, "avg_package": 6,
         "ranking": "NIRF #21", "speciality": "CS, ECE, Biotech",
         "note": "KIITEE exam. Good for students from eastern India."},

        {"name": "Amrita Vishwa Vidyapeetham", "location": "Coimbatore, Tamil Nadu", "type": "Deemed Private",
         "min_score": 68, "max_score": 83, "fee_lpa": 3.2, "avg_package": 6,
         "ranking": "NIRF #7 Overall", "speciality": "CS, ECE, Biotechnology",
         "note": "AEEE exam. Strong in research and biomedical engineering."},

        # ── Tier 4: Score 55–70 ──────────────────────────────────────────────
        {"name": "Lovely Professional University", "location": "Phagwara, Punjab", "type": "Private University",
         "min_score": 50, "max_score": 72, "fee_lpa": 2.8, "avg_package": 4.5,
         "ranking": "NIRF #51–100", "speciality": "CS, ECE, Management",
         "note": "Large university. Good for students who want diverse options."},

        {"name": "Chandigarh University", "location": "Mohali, Punjab", "type": "Private University",
         "min_score": 52, "max_score": 73, "fee_lpa": 2.5, "avg_package": 5,
         "ranking": "NIRF #26–50", "speciality": "CS, ECE, Mechanical",
         "note": "CUCET exam. Growing rapidly. Good placement drive."},

        {"name": "MIT Pune (MIT-WPU)", "location": "Pune, Maharashtra", "type": "Deemed Private",
         "min_score": 55, "max_score": 75, "fee_lpa": 3.0, "avg_package": 5.5,
         "ranking": "Top 75", "speciality": "CS, ECE, Design",
         "note": "Good option in Pune. Close to IT hub Hinjewadi."},

        {"name": "Shiv Nadar University", "location": "Greater Noida, UP", "type": "Private University",
         "min_score": 70, "max_score": 88, "fee_lpa": 5.5, "avg_package": 10,
         "ranking": "NIRF Top 50", "speciality": "CS, AI, Data Science",
         "note": "SNUSAT exam. Small campus, high quality faculty, research focus."},

        {"name": "Ashoka University (CS)", "location": "Sonipat, Haryana", "type": "Liberal Arts Private",
         "min_score": 75, "max_score": 92, "fee_lpa": 8.5, "avg_package": 10,
         "ranking": "Top Liberal Arts", "speciality": "CS + Liberal Arts combo",
         "note": "Liberal arts + CS. Great for interdisciplinary thinkers. High fee."},

        {"name": "Government Engineering College (State)", "location": "Various States", "type": "Government State",
         "min_score": 40, "max_score": 65, "fee_lpa": 0.5, "avg_package": 3.5,
         "ranking": "State Ranked", "speciality": "CS, ECE, Civil, Mechanical",
         "note": "State CET exams. Very affordable. Quality varies by state and college."},
    ],

    # ══════════════════════════════════════════════════════════════════════════
    # DATA SCIENCE / AI / ML
    # ══════════════════════════════════════════════════════════════════════════
    "data_science": [

        {"name": "IIT Bombay (M.Tech DS)", "location": "Mumbai", "type": "Government (IIT)",
         "min_score": 96, "max_score": 100, "fee_lpa": 0.4, "avg_package": 28,
         "ranking": "NIRF #3", "speciality": "M.Tech Data Science, AI",
         "note": "GATE CS/DA 99+ percentile. Best M.Tech DS program in India."},

        {"name": "IISc Bangalore (M.Tech AI)", "location": "Bangalore, Karnataka", "type": "Government (IISc)",
         "min_score": 97, "max_score": 100, "fee_lpa": 0.4, "avg_package": 30,
         "ranking": "NIRF #1 University", "speciality": "AI, Machine Learning, Research",
         "note": "GATE 99+ percentile. Best research institution in India for ML/AI."},

        {"name": "IIIT Hyderabad (M.Tech ML)", "location": "Hyderabad", "type": "Government (IIIT)",
         "min_score": 93, "max_score": 99, "fee_lpa": 1.5, "avg_package": 22,
         "ranking": "Top 25", "speciality": "ML, NLP, Computer Vision",
         "note": "PGEE exam. Research-oriented. Strong industry connections."},

        {"name": "IIM Calcutta (PGP BA)", "location": "Kolkata", "type": "Government (IIM)",
         "min_score": 90, "max_score": 99, "fee_lpa": 28, "avg_package": 32,
         "ranking": "NIRF #3 Management", "speciality": "Business Analytics",
         "note": "CAT 99+ percentile. Best Business Analytics program at IIMs."},

        {"name": "Chennai Mathematical Institute", "location": "Chennai, Tamil Nadu", "type": "Deemed",
         "min_score": 92, "max_score": 99, "fee_lpa": 0.4, "avg_package": 15,
         "ranking": "Top Research", "speciality": "Math, CS, Data Science",
         "note": "CMI entrance exam. World-class math and CS faculty."},

        {"name": "Praxis Business School (DS)", "location": "Kolkata/Bangalore", "type": "Private",
         "min_score": 65, "max_score": 85, "fee_lpa": 7.5, "avg_package": 8,
         "ranking": "Top DS Program", "speciality": "Practical Data Science program",
         "note": "No GATE needed. 11-month intensive program. Good for career switchers."},

        {"name": "GreatLakes Institute (PGDM BA)", "location": "Chennai/Gurgaon", "type": "Private",
         "min_score": 68, "max_score": 85, "fee_lpa": 14, "avg_package": 12,
         "ranking": "Top B-School", "speciality": "Business Analytics, Data Science",
         "note": "GMAT/CAT accepted. 1-year program. Good for working professionals."},

        {"name": "NMIMS Mumbai (Data Science)", "location": "Mumbai", "type": "Deemed Private",
         "min_score": 75, "max_score": 90, "fee_lpa": 8, "avg_package": 11,
         "ranking": "Top 20 Private", "speciality": "Applied Data Science",
         "note": "NMAT exam. Good industry exposure. Mumbai location advantage."},

        {"name": "Symbiosis Institute (Data Science)", "location": "Pune", "type": "Deemed Private",
         "min_score": 65, "max_score": 82, "fee_lpa": 5.5, "avg_package": 8,
         "ranking": "Top 30 Private", "speciality": "Data Science & Analytics",
         "note": "SNAP exam. Good analytics program. Pune IT sector access."},

        {"name": "CDAC (PG Diploma AI/ML)", "location": "Pune/Bangalore/Hyderabad", "type": "Government",
         "min_score": 55, "max_score": 80, "fee_lpa": 1.0, "avg_package": 6,
         "ranking": "Government Upskill", "speciality": "AI/ML, Big Data, Cloud",
         "note": "C-CAT exam. 6-month intensive. Govt-backed. Good for BE/BTech grads."},

        {"name": "NIIT University (Data Science)", "location": "Neemrana, Rajasthan", "type": "Private",
         "min_score": 55, "max_score": 75, "fee_lpa": 3.5, "avg_package": 6,
         "ranking": "Emerging", "speciality": "Applied Data Science",
         "note": "Industry-integrated curriculum. Work-integrated learning available."},
    ],

    # ══════════════════════════════════════════════════════════════════════════
    # MEDICINE / MBBS
    # ══════════════════════════════════════════════════════════════════════════
    "medicine": [

        # ── Score 650–720 (Top) ───────────────────────────────────────────────
        {"name": "AIIMS New Delhi", "location": "New Delhi", "type": "Government (AIIMS)",
         "min_score": 695, "max_score": 720, "fee_lpa": 0.1, "avg_package": 12,
         "ranking": "NIRF #1 Medical", "speciality": "All specialities. Best research hospital.",
         "note": "NEET 710+ score needed. Less than 100 seats. The dream institution."},

        {"name": "AIIMS Bhopal/Jodhpur/Patna", "location": "Multiple Cities", "type": "Government (AIIMS)",
         "min_score": 660, "max_score": 695, "fee_lpa": 0.1, "avg_package": 10,
         "ranking": "NIRF Top 10 Medical", "speciality": "All MBBS specialities",
         "note": "NEET 660–695. New AIIMS campuses. Same quality curriculum as Delhi AIIMS."},

        {"name": "JIPMER Puducherry", "location": "Puducherry", "type": "Government (Central)",
         "min_score": 660, "max_score": 700, "fee_lpa": 0.1, "avg_package": 11,
         "ranking": "NIRF #2 Medical", "speciality": "MBBS, Research",
         "note": "NEET 660+. Autonomous exam previously (now NEET). Excellent hospital."},

        {"name": "Maulana Azad Medical College", "location": "New Delhi", "type": "Government (State)",
         "min_score": 650, "max_score": 690, "fee_lpa": 0.15, "avg_package": 10,
         "ranking": "NIRF Top 15", "speciality": "MBBS, Clinical training",
         "note": "One of the best government medical colleges. Delhi quota for 85% seats."},

        # ── Score 550–650 (Good Government Colleges) ─────────────────────────
        {"name": "Grant Medical College Mumbai", "location": "Mumbai", "type": "Government (State)",
         "min_score": 590, "max_score": 650, "fee_lpa": 0.2, "avg_package": 9,
         "ranking": "NIRF Top 20", "speciality": "MBBS, Surgery",
         "note": "Maharashtra quota. JJ Hospital attached. Excellent clinical exposure."},

        {"name": "Madras Medical College", "location": "Chennai, Tamil Nadu", "type": "Government (State)",
         "min_score": 580, "max_score": 645, "fee_lpa": 0.2, "avg_package": 9,
         "ranking": "NIRF Top 25", "speciality": "MBBS",
         "note": "Oldest medical college in India. Tamil Nadu state quota."},

        {"name": "BJ Medical College", "location": "Ahmedabad, Gujarat", "type": "Government (State)",
         "min_score": 570, "max_score": 635, "fee_lpa": 0.2, "avg_package": 8,
         "ranking": "Top State Medical", "speciality": "MBBS",
         "note": "Gujarat state quota. Civil Hospital attached. Good clinical training."},

        {"name": "Lady Hardinge Medical College", "location": "New Delhi", "type": "Government (Central)",
         "min_score": 600, "max_score": 660, "fee_lpa": 0.1, "avg_package": 9,
         "ranking": "NIRF Top 20", "speciality": "MBBS (Women's College)",
         "note": "Women only. Central quota. One of the best for women in medicine."},

        # ── Score 450–550 (Private Medical Colleges) ─────────────────────────
        {"name": "Kasturba Medical College Manipal", "location": "Manipal, Karnataka", "type": "Deemed Private",
         "min_score": 500, "max_score": 600, "fee_lpa": 22, "avg_package": 8,
         "ranking": "NIRF Top 10 Medical", "speciality": "MBBS, Research",
         "note": "NEET 500+. High fees but excellent teaching and hospital. Good for private."},

        {"name": "St John's Medical College", "location": "Bangalore, Karnataka", "type": "Private (Minority)",
         "min_score": 490, "max_score": 580, "fee_lpa": 15, "avg_package": 8,
         "ranking": "Top Private", "speciality": "MBBS, Community Medicine",
         "note": "Excellent private medical college. Catholic minority institution."},

        {"name": "Amrita Institute of Medical Sciences", "location": "Kochi, Kerala", "type": "Deemed Private",
         "min_score": 480, "max_score": 570, "fee_lpa": 18, "avg_package": 7,
         "ranking": "Top Private", "speciality": "MBBS, Superspeciality",
         "note": "AIMS exam + NEET. Strong super-specialty hospital attached."},

        {"name": "CMC Vellore (Christian Medical College)", "location": "Vellore, Tamil Nadu", "type": "Private (Minority)",
         "min_score": 560, "max_score": 640, "fee_lpa": 2.5, "avg_package": 9,
         "ranking": "NIRF #4 Medical", "speciality": "MBBS, Research, Rare diseases",
         "note": "Own entrance + NEET. Low fee private college. Highly competitive. Mission-driven."},

        # ── Score 350–450 (Lower cutoff private colleges) ────────────────────
        {"name": "SRM Medical College", "location": "Kattankulathur, Tamil Nadu", "type": "Deemed Private",
         "min_score": 400, "max_score": 520, "fee_lpa": 24, "avg_package": 6,
         "ranking": "State Ranked", "speciality": "MBBS",
         "note": "NEET 400+. High fees. Decent hospital exposure. Check accreditation."},

        {"name": "D Y Patil Medical College", "location": "Pune/Navi Mumbai", "type": "Deemed Private",
         "min_score": 380, "max_score": 500, "fee_lpa": 25, "avg_package": 6,
         "ranking": "State Ranked", "speciality": "MBBS",
         "note": "Management quota available. High fees. Good infrastructure."},
    ],

    # ══════════════════════════════════════════════════════════════════════════
    # LAW
    # ══════════════════════════════════════════════════════════════════════════
    "law": [

        # ── Score 95–100 (CLAT) ───────────────────────────────────────────────
        {"name": "NLU Delhi (NLU-D)", "location": "New Delhi", "type": "Government (NLU)",
         "min_score": 97, "max_score": 100, "fee_lpa": 1.8, "avg_package": 18,
         "ranking": "NIRF #1 Law", "speciality": "Corporate Law, IPR, International Law",
         "note": "AILET exam (separate from CLAT). 80 seats only. Best placements."},

        {"name": "NALSAR Hyderabad", "location": "Hyderabad, Telangana", "type": "Government (NLU)",
         "min_score": 95, "max_score": 99, "fee_lpa": 1.5, "avg_package": 16,
         "ranking": "NIRF #2 Law", "speciality": "Constitutional Law, IPR",
         "note": "CLAT top 200. Excellent faculty and placements in Hyderabad."},

        {"name": "NLSIU Bangalore", "location": "Bangalore, Karnataka", "type": "Government (NLU)",
         "min_score": 95, "max_score": 100, "fee_lpa": 1.6, "avg_package": 17,
         "ranking": "NIRF #3 Law", "speciality": "Constitutional, Corporate, Criminal Law",
         "note": "First NLU established. CLAT top 100. Strong alumni network."},

        {"name": "WBNUJS Kolkata", "location": "Kolkata, West Bengal", "type": "Government (NLU)",
         "min_score": 90, "max_score": 97, "fee_lpa": 1.4, "avg_package": 14,
         "ranking": "NIRF Top 5 Law", "speciality": "International Law, Corporate",
         "note": "CLAT top 400. Strong in East India. Good research culture."},

        {"name": "NLU Jodhpur", "location": "Jodhpur, Rajasthan", "type": "Government (NLU)",
         "min_score": 88, "max_score": 95, "fee_lpa": 1.4, "avg_package": 12,
         "ranking": "NIRF Top 10 Law", "speciality": "Corporate, Commercial Law",
         "note": "CLAT top 600. Good placements in Delhi/Mumbai firms."},

        {"name": "NLU Bhopal (NLIU)", "location": "Bhopal, Madhya Pradesh", "type": "Government (NLU)",
         "min_score": 82, "max_score": 91, "fee_lpa": 1.3, "avg_package": 10,
         "ranking": "NIRF Top 15 Law", "speciality": "Criminal, Constitutional Law",
         "note": "CLAT top 1000. Good mid-tier NLU with decent placements."},

        # ── Score 70–85 ───────────────────────────────────────────────────────
        {"name": "Symbiosis Law School Pune", "location": "Pune, Maharashtra", "type": "Deemed Private",
         "min_score": 72, "max_score": 88, "fee_lpa": 4.5, "avg_package": 8,
         "ranking": "Top Private Law", "speciality": "Corporate, International Law",
         "note": "SLAT exam. Good private option. Pune location advantage."},

        {"name": "Jindal Global Law School", "location": "Sonipat, Haryana", "type": "Private University",
         "min_score": 75, "max_score": 92, "fee_lpa": 12, "avg_package": 10,
         "ranking": "QS World Top 100 Law", "speciality": "International Law, LLM",
         "note": "JGU entrance exam. Internationally recognized. High fee but world-class."},

        {"name": "ILS Law College Pune", "location": "Pune, Maharashtra", "type": "Government Affiliated",
         "min_score": 60, "max_score": 78, "fee_lpa": 0.8, "avg_package": 5,
         "ranking": "State Top", "speciality": "General Law",
         "note": "Affordable. Good for Maharashtra state bar. Litigation focused."},

        {"name": "Campus Law Centre DU", "location": "New Delhi", "type": "Government (DU)",
         "min_score": 65, "max_score": 82, "fee_lpa": 0.5, "avg_package": 5,
         "ranking": "DU Top", "speciality": "General Law, Litigation",
         "note": "Delhi University. Affordable. Supreme Court proximity advantage."},

        {"name": "Government Law College Mumbai", "location": "Mumbai", "type": "Government State",
         "min_score": 62, "max_score": 80, "fee_lpa": 0.3, "avg_package": 5,
         "ranking": "State Top", "speciality": "General Law",
         "note": "Oldest law college in Asia. Very affordable. Strong litigation bar."},
    ],

    # ══════════════════════════════════════════════════════════════════════════
    # BUSINESS / MBA
    # ══════════════════════════════════════════════════════════════════════════
    "business": [

        # ── CAT 99+ percentile ────────────────────────────────────────────────
        {"name": "IIM Ahmedabad", "location": "Ahmedabad, Gujarat", "type": "Government (IIM)",
         "min_score": 99, "max_score": 100, "fee_lpa": 34, "avg_package": 34,
         "ranking": "NIRF #1 Management", "speciality": "General Management, Finance",
         "note": "CAT 99.5+ percentile. Average package ₹34L (2024). Gateway to McKinsey/BCG."},

        {"name": "IIM Bangalore", "location": "Bangalore, Karnataka", "type": "Government (IIM)",
         "min_score": 99, "max_score": 100, "fee_lpa": 33, "avg_package": 33,
         "ranking": "NIRF #2 Management", "speciality": "Strategy, Entrepreneurship",
         "note": "CAT 99+ percentile. PGP and PGPEM. Strong in tech + management combo."},

        {"name": "IIM Calcutta", "location": "Kolkata, West Bengal", "type": "Government (IIM)",
         "min_score": 98, "max_score": 100, "fee_lpa": 31, "avg_package": 31,
         "ranking": "NIRF #3 Management", "speciality": "Finance, Analytics",
         "note": "CAT 99+ percentile. Best for Finance. Strong Wall Street connections."},

        {"name": "IIM Lucknow", "location": "Lucknow, Uttar Pradesh", "type": "Government (IIM)",
         "min_score": 96, "max_score": 99, "fee_lpa": 22, "avg_package": 25,
         "ranking": "NIRF Top 5", "speciality": "Agri Business, Rural Management",
         "note": "CAT 97+ percentile. Good for FMCG, rural management roles."},

        {"name": "FMS Delhi", "location": "New Delhi", "type": "Government (DU)",
         "min_score": 98, "max_score": 100, "fee_lpa": 0.2, "avg_package": 28,
         "ranking": "NIRF Top 5", "speciality": "General Management",
         "note": "CAT 98.5+ percentile. Lowest fee (₹20k total!) with top placements. Best ROI MBA."},

        {"name": "IIM Kozhikode", "location": "Kozhikode, Kerala", "type": "Government (IIM)",
         "min_score": 94, "max_score": 98, "fee_lpa": 20, "avg_package": 22,
         "ranking": "NIRF Top 10", "speciality": "General Management",
         "note": "CAT 95+ percentile. Beautiful campus. Growing placement record."},

        {"name": "XLRI Jamshedpur", "location": "Jamshedpur, Jharkhand", "type": "Private (Jesuit)",
         "min_score": 95, "max_score": 99, "fee_lpa": 28, "avg_package": 28,
         "ranking": "NIRF Top 10", "speciality": "HRM, Business Management",
         "note": "XAT exam. Best HR management program in India. Strong industry ties."},

        {"name": "ISB Hyderabad", "location": "Hyderabad, Telangana", "type": "Private",
         "min_score": 85, "max_score": 99, "fee_lpa": 40, "avg_package": 30,
         "ranking": "FT Global Top 30", "speciality": "1-year MBA for professionals",
         "note": "GMAT 700+ or CAT 95+. Minimum 2 years work experience. Top global MBA."},

        # ── CAT 85–95 percentile ──────────────────────────────────────────────
        {"name": "MDI Gurgaon", "location": "Gurgaon, Haryana", "type": "Government Aided",
         "min_score": 94, "max_score": 98, "fee_lpa": 22, "avg_package": 23,
         "ranking": "NIRF Top 10", "speciality": "General Management",
         "note": "CAT 94+ percentile. Delhi NCR location. Good industry connect."},

        {"name": "SP Jain Mumbai", "location": "Mumbai, Maharashtra", "type": "Private",
         "min_score": 88, "max_score": 96, "fee_lpa": 23, "avg_package": 20,
         "ranking": "NIRF Top 15", "speciality": "Finance, Marketing",
         "note": "SPJAT exam. Mumbai advantage for Finance/BFSI placements."},

        {"name": "NMIMS Mumbai", "location": "Mumbai", "type": "Deemed Private",
         "min_score": 85, "max_score": 95, "fee_lpa": 24, "avg_package": 18,
         "ranking": "NIRF Top 20", "speciality": "Finance, Pharma Management",
         "note": "NMAT exam. Good for Finance and Pharma sector placements."},

        {"name": "Symbiosis (SIBM Pune)", "location": "Pune", "type": "Deemed Private",
         "min_score": 80, "max_score": 92, "fee_lpa": 18, "avg_package": 14,
         "ranking": "NIRF Top 25", "speciality": "General Management",
         "note": "SNAP exam. Good option for Maharashtra students. Decent placements."},

        # ── CAT 70–85 percentile ──────────────────────────────────────────────
        {"name": "TAPMI Manipal", "location": "Manipal, Karnataka", "type": "Private",
         "min_score": 72, "max_score": 85, "fee_lpa": 16, "avg_package": 11,
         "ranking": "NIRF Top 50", "speciality": "Finance, BKFS",
         "note": "CAT/XAT 70+. Good BFSI placements. Manipal brand value."},

        {"name": "FORE School of Management", "location": "New Delhi", "type": "Private",
         "min_score": 75, "max_score": 88, "fee_lpa": 14, "avg_package": 12,
         "ranking": "Top 30", "speciality": "General Management",
         "note": "CAT 75+. Delhi location advantage. Good for FMCG and consulting."},

        {"name": "IIM Ranchi/Kashipur/Udaipur", "location": "Multiple Locations", "type": "Government (IIM)",
         "min_score": 85, "max_score": 93, "fee_lpa": 16, "avg_package": 16,
         "ranking": "NIRF Top 25", "speciality": "General Management, Rural",
         "note": "CAT 85+ percentile. Newer IIMs. Good ROI. Growing placements."},
    ],

    # ══════════════════════════════════════════════════════════════════════════
    # DESIGN
    # ══════════════════════════════════════════════════════════════════════════
    "design": [

        {"name": "NID Ahmedabad", "location": "Ahmedabad, Gujarat", "type": "Government (NID)",
         "min_score": 90, "max_score": 100, "fee_lpa": 1.8, "avg_package": 12,
         "ranking": "Best Design School India", "speciality": "Industrial, Communication, Film Design",
         "note": "NID DAT Prelims + Mains. 2-stage entrance. Best portfolio school."},

        {"name": "NID Bangalore", "location": "Bangalore, Karnataka", "type": "Government (NID)",
         "min_score": 87, "max_score": 98, "fee_lpa": 1.8, "avg_package": 10,
         "ranking": "Top 3 Design", "speciality": "UX, Industrial Design",
         "note": "NID DAT. Bangalore tech ecosystem proximity. Strong UX placements."},

        {"name": "IIT Bombay (B.Des/M.Des)", "location": "Mumbai", "type": "Government (IIT)",
         "min_score": 93, "max_score": 100, "fee_lpa": 2.5, "avg_package": 18,
         "ranking": "Top Design India", "speciality": "Interaction Design, Visual Communication",
         "note": "UCEED for B.Des. CEED for M.Des. IIT brand + design skills = great combo."},

        {"name": "IIT Delhi (Design)", "location": "New Delhi", "type": "Government (IIT)",
         "min_score": 92, "max_score": 99, "fee_lpa": 2.4, "avg_package": 16,
         "ranking": "Top 5 Design", "speciality": "Industrial Design",
         "note": "UCEED/CEED exam. Strong industry connections in Delhi NCR."},

        {"name": "NIFT Delhi", "location": "New Delhi", "type": "Government (NIFT)",
         "min_score": 78, "max_score": 93, "fee_lpa": 1.5, "avg_package": 7,
         "ranking": "Best Fashion/Textile Design", "speciality": "Fashion, Textile, Leather Design",
         "note": "NIFT entrance exam. Best for fashion design. 16 campuses across India."},

        {"name": "Pearl Academy", "location": "Delhi/Mumbai/Jaipur/Chennai", "type": "Private",
         "min_score": 62, "max_score": 82, "fee_lpa": 5.5, "avg_package": 5,
         "ranking": "Top Private Design", "speciality": "Fashion, Communication, Interior",
         "note": "Own entrance exam. Practical curriculum. Good for fashion industry."},

        {"name": "Srishti Manipal (Design)", "location": "Bangalore", "type": "Deemed Private",
         "min_score": 65, "max_score": 83, "fee_lpa": 5.0, "avg_package": 6,
         "ranking": "Top 10 Design Private", "speciality": "UX, Digital Design, Film",
         "note": "Portfolio-based admission. Strong UX design and digital media programs."},

        {"name": "UID Ahmedabad", "location": "Ahmedabad, Gujarat", "type": "Private",
         "min_score": 68, "max_score": 85, "fee_lpa": 4.5, "avg_package": 6,
         "ranking": "Top Design Private", "speciality": "Product, Visual Communication",
         "note": "Portfolio + entrance test. Good industry connections in Gujarat."},

        {"name": "MIT Institute of Design", "location": "Pune", "type": "Private",
         "min_score": 60, "max_score": 78, "fee_lpa": 4.2, "avg_package": 5,
         "ranking": "Top 15 Design", "speciality": "Industrial, Interior, Fashion",
         "note": "MIID entrance exam. Good for Pune/Mumbai design industry."},
    ],

    # ══════════════════════════════════════════════════════════════════════════
    # ARTS & HUMANITIES
    # ══════════════════════════════════════════════════════════════════════════
    "arts": [

        {"name": "JNU (School of Arts & Aesthetics)", "location": "New Delhi", "type": "Government Central",
         "min_score": 88, "max_score": 99, "fee_lpa": 0.1, "avg_package": 5,
         "ranking": "NIRF #2 University", "speciality": "Humanities, International Relations",
         "note": "JNUEE entrance exam. Research-focused. Low fees. Strong academics."},

        {"name": "Delhi University (Top Colleges)", "location": "New Delhi", "type": "Government Central",
         "min_score": 82, "max_score": 97, "fee_lpa": 0.2, "avg_package": 5,
         "ranking": "Top DU Colleges", "speciality": "English, History, Economics, Political Science",
         "note": "CUET exam. Colleges: St Stephens, Miranda, SRCC (economics). Strong alumni."},

        {"name": "Jadavpur University", "location": "Kolkata, West Bengal", "type": "Government State",
         "min_score": 80, "max_score": 95, "fee_lpa": 0.2, "avg_package": 5,
         "ranking": "NIRF Top 10 University", "speciality": "Arts, Science, Engineering",
         "note": "Very affordable. Strong academic culture. Good for research."},

        {"name": "Presidency University Kolkata", "location": "Kolkata", "type": "Government State",
         "min_score": 78, "max_score": 93, "fee_lpa": 0.2, "avg_package": 5,
         "ranking": "Heritage Institution", "speciality": "History, Economics, Philosophy",
         "note": "200-year-old institution. Strong liberal arts culture."},

        {"name": "SRCC Delhi (Economics)", "location": "New Delhi", "type": "Government (DU College)",
         "min_score": 91, "max_score": 99, "fee_lpa": 0.2, "avg_package": 8,
         "ranking": "Best Economics UG", "speciality": "Economics (BCom Hons)",
         "note": "CUET. 99%+ CUET for Economics at SRCC. Gateway to IIM/finance careers."},

        {"name": "Symbiosis (Mass Communication)", "location": "Pune", "type": "Deemed Private",
         "min_score": 68, "max_score": 85, "fee_lpa": 4.0, "avg_package": 5,
         "ranking": "Top Private Mass Comm", "speciality": "Journalism, Media, PR",
         "note": "SET exam. Good for media industry. Pune connects to Bollywood/media."},

        {"name": "Xavier's College Mumbai/Kolkata", "location": "Mumbai/Kolkata", "type": "Private (Jesuit)",
         "min_score": 80, "max_score": 95, "fee_lpa": 0.5, "avg_package": 5,
         "ranking": "Top Private Arts", "speciality": "Arts, Commerce, Science",
         "note": "Own entrance. Excellent liberal arts education. Great alumni network."},

        {"name": "Fergusson College", "location": "Pune, Maharashtra", "type": "Government State",
         "min_score": 65, "max_score": 82, "fee_lpa": 0.2, "avg_package": 4,
         "ranking": "State Top", "speciality": "Arts, Science, Commerce",
         "note": "State CET. Affordable. Good Pune social sciences education."},
    ],

    # ══════════════════════════════════════════════════════════════════════════
    # SCIENCE (B.Sc / M.Sc)
    # ══════════════════════════════════════════════════════════════════════════
    "science": [

        {"name": "IISc Bangalore (B.Sc Research)", "location": "Bangalore", "type": "Government (IISc)",
         "min_score": 97, "max_score": 100, "fee_lpa": 0.3, "avg_package": 12,
         "ranking": "NIRF #1 Research", "speciality": "Physics, Chemistry, Biology, Math",
         "note": "KVPY/JEE Advanced. Best pure science undergraduate in India. Research-focused."},

        {"name": "TIFR Mumbai (M.Sc & PhD)", "location": "Mumbai", "type": "Government (DAE)",
         "min_score": 95, "max_score": 100, "fee_lpa": 0.0, "avg_package": 10,
         "ranking": "Best Research India", "speciality": "Physics, Math, CS, Biology",
         "note": "TIFR GS exam. Fully funded PhD. Stipend ₹37k–₹55k/month. World-class research."},

        {"name": "IIT (Science Departments)", "location": "All IIT Campuses", "type": "Government (IIT)",
         "min_score": 94, "max_score": 100, "fee_lpa": 1.0, "avg_package": 10,
         "ranking": "NIRF Top 10", "speciality": "Physics, Chemistry, Math, Biology",
         "note": "JEE Advanced. Science at IIT opens research + tech + data science paths."},

        {"name": "NISER Bhubaneswar", "location": "Bhubaneswar, Odisha", "type": "Government (DAE)",
         "min_score": 88, "max_score": 97, "fee_lpa": 0.3, "avg_package": 8,
         "ranking": "Top Science Research", "speciality": "Integrated M.Sc in Sciences",
         "note": "NEST exam. Funded research institution. 5-year integrated program."},

        {"name": "IISER (All Campuses)", "location": "Pune/Mohali/Bhopal/Kolkata/Trivandrum", "type": "Government",
         "min_score": 87, "max_score": 96, "fee_lpa": 0.5, "avg_package": 8,
         "ranking": "Top Research Institutes", "speciality": "Pure and Applied Sciences",
         "note": "IISER Aptitude Test/JEE/KVPY. Research-focused 5-year BS-MS programs."},

        {"name": "University of Delhi (Science)", "location": "New Delhi", "type": "Government Central",
         "min_score": 75, "max_score": 92, "fee_lpa": 0.2, "avg_package": 5,
         "ranking": "Top DU Colleges", "speciality": "Physics, Chemistry, Math, Botany, Zoology",
         "note": "CUET exam. Colleges: Hindu, Kirori Mal, Hansraj. Affordable quality education."},

        {"name": "Fergusson College (Science)", "location": "Pune", "type": "Government State",
         "min_score": 65, "max_score": 82, "fee_lpa": 0.2, "avg_package": 4,
         "ranking": "State Top", "speciality": "Physics, Chemistry, Mathematics",
         "note": "State CET. Pune's best affordable science college."},

        {"name": "Ramnarain Ruia College", "location": "Mumbai", "type": "Government State",
         "min_score": 70, "max_score": 88, "fee_lpa": 0.2, "avg_package": 4,
         "ranking": "Mumbai Top", "speciality": "Physics, Chemistry, Life Sciences",
         "note": "Mumbai University affiliated. Strong science culture. Affordable."},
    ],

    # ══════════════════════════════════════════════════════════════════════════
    # EDUCATION / B.Ed / M.Ed
    # ══════════════════════════════════════════════════════════════════════════
    "education": [

        {"name": "TISS Mumbai (M.A Education)", "location": "Mumbai", "type": "Government (Central)",
         "min_score": 85, "max_score": 98, "fee_lpa": 0.4, "avg_package": 6,
         "ranking": "NIRF #5 Social Science", "speciality": "Education Policy, School Leadership",
         "note": "TISS-NET exam. Best education research institution in India."},

        {"name": "RIE (Regional Institutes of Education)", "location": "Bhopal/Bhubaneswar/Ajmer/Mysore", "type": "Government (NCERT)",
         "min_score": 65, "max_score": 82, "fee_lpa": 0.2, "avg_package": 4,
         "ranking": "Government Top", "speciality": "B.Sc B.Ed Integrated, M.Ed",
         "note": "NCERT-run. Best government B.Ed programs. Direct state govt job pathway."},

        {"name": "Jamia Millia Islamia (B.Ed)", "location": "New Delhi", "type": "Government Central",
         "min_score": 62, "max_score": 80, "fee_lpa": 0.3, "avg_package": 4,
         "ranking": "NIRF Top 15 University", "speciality": "Education, Teacher Training",
         "note": "JMI entrance exam. Affordable central university. Good Delhi teaching jobs."},

        {"name": "Lady Irwin College DU", "location": "New Delhi", "type": "Government (DU)",
         "min_score": 68, "max_score": 85, "fee_lpa": 0.3, "avg_package": 4,
         "ranking": "DU Top", "speciality": "Education, Home Science, Nutrition",
         "note": "CUET exam. Women's college. Strong school education focus."},

        {"name": "BHU (Faculty of Education)", "location": "Varanasi, UP", "type": "Government Central",
         "min_score": 60, "max_score": 78, "fee_lpa": 0.3, "avg_package": 4,
         "ranking": "Central University", "speciality": "B.Ed, M.Ed",
         "note": "BHU UET entrance. Affordable. Strong in North India."},

        {"name": "State B.Ed Colleges", "location": "All States", "type": "Government State",
         "min_score": 40, "max_score": 65, "fee_lpa": 0.2, "avg_package": 3.5,
         "ranking": "State Ranked", "speciality": "B.Ed",
         "note": "State CET. Affordable. Required for TGT/PGT government teaching jobs."},
    ],
}

# ─── Helper function ──────────────────────────────────────────────────────────

# Score normalization: all fields stored as 0-100 percentile equivalent
# Convert raw user input to normalized 0-100 scale per field
def normalize_score(field: str, raw_score: float) -> float:
    """
    Convert user-entered score (0-100) to percentile equivalent used in DB.
    All DB scores are already stored on 0-100 percentile scale.
    For medicine: user enters NEET score (0-720), normalize to 0-100.
    For JEE fields: user enters percentile (0-100), use directly.
    For CAT fields: user enters percentile (0-100), use directly.
    If user enters 0-100 for any field, treat as percentile directly.
    """
    field_key = field.lower().replace(' ', '_')
    # If user entered a NEET-like score (100-720 range), normalize to 0-100
    if raw_score > 100:
        if field_key == 'medicine':
            # NEET max = 720, normalize to 0-100
            return round((raw_score / 720) * 100, 1)
        else:
            # JEE raw marks etc — normalize to 0-100
            return round(min(raw_score / 3.6, 100), 1)
    # Already 0-100 scale
    return raw_score


def get_colleges_for_score(field: str, score: float) -> dict:
    """
    Return colleges categorised as reach / match / safe.
    Always returns results — expands search window if needed.
    Handles all score scales (0-100 percentile, NEET 0-720, etc.)
    """
    # Normalize score to 0-100 scale
    norm_score = normalize_score(field, score)

    field_key    = field.lower().replace(' ', '_')
    all_colleges = COLLEGES.get(field_key, COLLEGES.get('engineering', []))

    if not all_colleges:
        return {'reach': [], 'match': [], 'safe': [], 'score': norm_score, 'field': field}

    # Sort all by min_score descending
    sorted_cols = sorted(all_colleges, key=lambda x: x['min_score'], reverse=True)

    # Dynamic window — find colleges near the score
    reach, match, safe = [], [], []

    for c in sorted_cols:
        ms = c['min_score']
        if ms > norm_score + 1:
            # Above score — reach (only within 20 points above)
            if ms <= norm_score + 20:
                reach.append(c)
        elif ms >= norm_score - 8:
            # Within 8 points below — match
            match.append(c)
        else:
            # More than 8 below — safe
            safe.append(c)

    # If any bucket is empty, widen the window
    if not reach:
        # Pick top 3 colleges above current score (even if far)
        reach = [c for c in sorted_cols if c['min_score'] > norm_score][:3]

    if not match:
        # Pick colleges closest to score
        match = sorted(all_colleges,
                       key=lambda x: abs(x['min_score'] - norm_score))[:4]

    if not safe:
        # Pick lowest min_score colleges
        safe = sorted(all_colleges, key=lambda x: x['min_score'])[:3]

    # Deduplicate across buckets (match/safe should not overlap)
    reach_names = {c['name'] for c in reach}
    match       = [c for c in match if c['name'] not in reach_names]
    match_names = {c['name'] for c in match} | reach_names
    safe        = [c for c in safe if c['name'] not in match_names]

    return {
        'reach': reach[:4],
        'match': match[:5],
        'safe':  safe[:5],
        'score': norm_score,
        'field': field,
        'note':  _score_note(field_key, score, norm_score),
    }


def _score_note(field: str, raw: float, normalized: float) -> str:
    """Helpful note explaining the score interpretation."""
    if raw > 100 and field == 'medicine':
        return f"NEET score {raw:.0f}/720 = {normalized:.0f} percentile equivalent"
    elif raw > 100:
        return f"Raw score {raw:.0f} normalized to {normalized:.0f}/100"
    notes = {
        'medicine':      f"Score {raw:.0f}/100 treated as NEET percentile. For NEET: multiply by 7.2 for raw score.",
        'engineering':   f"Score {raw:.0f}/100 treated as JEE percentile.",
        'business':      f"Score {raw:.0f}/100 treated as CAT percentile.",
        'law':           f"Score {raw:.0f}/100 treated as CLAT percentile.",
        'data_science':  f"Score {raw:.0f}/100 treated as GATE/entrance percentile.",
    }
    return notes.get(field, f"Score {raw:.0f}/100")


# ─── Additional colleges appended to COLLEGES dict ───────────────────────────
# Merge these into the existing COLLEGES dict by adding to each field's list

ADDITIONAL_COLLEGES = {
    "engineering": [
        # More NITs
        {"name": "NIT Calicut", "location": "Kozhikode, Kerala", "type": "Government (NIT)",
         "min_score": 84, "max_score": 93, "fee_lpa": 1.4, "avg_package": 10,
         "ranking": "NIRF Top 25", "speciality": "CS, ECE, Civil",
         "note": "JEE Mains 95+ percentile. Strong in Kerala/South India IT sector."},
        {"name": "NIT Allahabad (MNNIT)", "location": "Allahabad, UP", "type": "Government (NIT)",
         "min_score": 83, "max_score": 92, "fee_lpa": 1.4, "avg_package": 9,
         "ranking": "NIRF Top 30", "speciality": "CS, ECE, Mechanical",
         "note": "JEE Mains 93+ percentile. Strong campus in North India."},
        {"name": "NIT Bhopal (MANIT)", "location": "Bhopal, MP", "type": "Government (NIT)",
         "min_score": 80, "max_score": 90, "fee_lpa": 1.4, "avg_package": 8,
         "ranking": "NIRF Top 40", "speciality": "CS, Mechanical, Civil",
         "note": "JEE Mains 90+ percentile. Good for central India placements."},
        {"name": "NIT Rourkela", "location": "Rourkela, Odisha", "type": "Government (NIT)",
         "min_score": 82, "max_score": 91, "fee_lpa": 1.4, "avg_package": 9,
         "ranking": "NIRF Top 20", "speciality": "CS, Metallurgy, Mining",
         "note": "One of the original NITs. Strong in steel/mining industry connections."},
        {"name": "NIT Kurukshetra", "location": "Kurukshetra, Haryana", "type": "Government (NIT)",
         "min_score": 79, "max_score": 88, "fee_lpa": 1.4, "avg_package": 8,
         "ranking": "NIRF Top 50", "speciality": "CS, ECE, Electrical",
         "note": "JEE Mains 88+ percentile. Good placement in Gurgaon/Delhi NCR companies."},
        # More IITs
        {"name": "IIT Indore", "location": "Indore, MP", "type": "Government (IIT)",
         "min_score": 93, "max_score": 97, "fee_lpa": 2.1, "avg_package": 14,
         "ranking": "NIRF Top 15", "speciality": "CS, Electrical, Mechanical",
         "note": "New IIT with strong placements. JEE Advanced AIR < 3000."},
        {"name": "IIT Gandhinagar", "location": "Gandhinagar, Gujarat", "type": "Government (IIT)",
         "min_score": 92, "max_score": 97, "fee_lpa": 2.1, "avg_package": 14,
         "ranking": "NIRF Top 15", "speciality": "CS, Materials, Cognitive Science",
         "note": "Liberal arts + engineering approach. Unique interdisciplinary programs."},
        {"name": "IIT Hyderabad", "location": "Hyderabad, Telangana", "type": "Government (IIT)",
         "min_score": 93, "max_score": 97, "fee_lpa": 2.2, "avg_package": 15,
         "ranking": "NIRF Top 12", "speciality": "CS, AI, Design",
         "note": "Growing fast with Hyderabad tech ecosystem. JEE Advanced AIR < 2500."},
        {"name": "IIT Jodhpur", "location": "Jodhpur, Rajasthan", "type": "Government (IIT)",
         "min_score": 90, "max_score": 96, "fee_lpa": 2.1, "avg_package": 12,
         "ranking": "NIRF Top 20", "speciality": "CS, Electrical, AI",
         "note": "Newer IIT with focus on AI/ML. Good placement growth trajectory."},
        # More private/deemed
        {"name": "BITS Pilani (Hyderabad Campus)", "location": "Hyderabad, Telangana", "type": "Deemed Private",
         "min_score": 85, "max_score": 93, "fee_lpa": 5.0, "avg_package": 17,
         "ranking": "Top 30", "speciality": "CS, EE, Mechanical",
         "note": "BITSAT 350+. Strong Hyderabad tech campus. Same curriculum as Pilani."},
        {"name": "PSG College of Technology", "location": "Coimbatore, Tamil Nadu", "type": "Government Aided",
         "min_score": 72, "max_score": 86, "fee_lpa": 1.2, "avg_package": 7,
         "ranking": "State Top 5", "speciality": "CS, ECE, Mechanical",
         "note": "Top autonomous college in Tamil Nadu. Strong industrial connections."},
        {"name": "Jadavpur University (Engineering)", "location": "Kolkata, West Bengal", "type": "Government State",
         "min_score": 80, "max_score": 90, "fee_lpa": 0.4, "avg_package": 9,
         "ranking": "NIRF Top 10 University", "speciality": "CS, ECE, Chemical, Printing",
         "note": "WBJEE exam. Excellent engineering at very low fees. Strong Kolkata alumni."},
        {"name": "College of Engineering Pune (COEP)", "location": "Pune, Maharashtra", "type": "Government State",
         "min_score": 78, "max_score": 88, "fee_lpa": 0.8, "avg_package": 8,
         "ranking": "State Top 5", "speciality": "CS, Mechanical, Civil",
         "note": "MHT-CET exam. One of Maharashtra's oldest and best engineering colleges."},
        {"name": "Veermata Jijabai Technological Institute (VJTI)", "location": "Mumbai, Maharashtra", "type": "Government State",
         "min_score": 78, "max_score": 88, "fee_lpa": 0.8, "avg_package": 8,
         "ranking": "State Top 5 Maharashtra", "speciality": "CS, Mechanical, Civil, Textile",
         "note": "MHT-CET exam. Mumbai location = easy access to Navi Mumbai and BKC tech companies."},
        {"name": "Government Engineering College Thrissur", "location": "Thrissur, Kerala", "type": "Government State",
         "min_score": 65, "max_score": 80, "fee_lpa": 0.3, "avg_package": 5,
         "ranking": "Kerala State Top", "speciality": "CS, ECE, Mechanical",
         "note": "KEAM exam. Affordable quality engineering in Kerala."},
    ],

    "medicine": [
        {"name": "Maulana Azad Medical College", "location": "New Delhi", "type": "Government (State)",
         "min_score": 88, "max_score": 95, "fee_lpa": 0.2, "avg_package": 10,
         "ranking": "NIRF Top 15", "speciality": "MBBS with top Delhi hospital attachment",
         "note": "NEET 90+ percentile. Attached to LNJP Hospital. Strong clinical training in Delhi."},
        {"name": "Madras Medical College", "location": "Chennai, Tamil Nadu", "type": "Government (State)",
         "min_score": 82, "max_score": 91, "fee_lpa": 0.2, "avg_package": 9,
         "ranking": "Top 10 State Medical", "speciality": "MBBS, diverse clinical exposure",
         "note": "NEET + TN MRB counselling. Oldest medical college in India (1835). Massive hospital."},
        {"name": "Seth GS Medical College & KEM", "location": "Mumbai, Maharashtra", "type": "Government (State)",
         "min_score": 82, "max_score": 92, "fee_lpa": 0.2, "avg_package": 9,
         "ranking": "Top 10 Medical", "speciality": "MBBS + super-specialty exposure",
         "note": "Maharashtra CET. KEM Hospital attached — one of India's busiest hospitals. Excellent training."},
        {"name": "Bangalore Medical College (BMC)", "location": "Bangalore, Karnataka", "type": "Government (State)",
         "min_score": 80, "max_score": 90, "fee_lpa": 0.2, "avg_package": 8,
         "ranking": "State Top", "speciality": "MBBS",
         "note": "NEET + Karnataka CET. Victoria Hospital attached. Bangalore location advantage."},
        {"name": "Osmania Medical College", "location": "Hyderabad, Telangana", "type": "Government (State)",
         "min_score": 78, "max_score": 88, "fee_lpa": 0.2, "avg_package": 8,
         "ranking": "State Top", "speciality": "MBBS",
         "note": "TS EAMCET/NEET. Old prestigious medical college in Hyderabad."},
        {"name": "Jawaharlal Nehru Medical College (AMU)", "location": "Aligarh, UP", "type": "Government Central",
         "min_score": 75, "max_score": 86, "fee_lpa": 0.3, "avg_package": 7,
         "ranking": "Central University Medical", "speciality": "MBBS",
         "note": "NEET + AMU entrance. Good quality government medical education."},
        {"name": "Shyam Shah Medical College", "location": "Rewa, MP", "type": "Government (State)",
         "min_score": 60, "max_score": 75, "fee_lpa": 0.3, "avg_package": 6,
         "ranking": "State Medical", "speciality": "MBBS",
         "note": "MP counselling. Affordable government medical college for students with mid-range NEET scores."},
        {"name": "Government Medical College Aurangabad", "location": "Aurangabad, Maharashtra", "type": "Government (State)",
         "min_score": 62, "max_score": 76, "fee_lpa": 0.2, "avg_package": 6,
         "ranking": "State Medical", "speciality": "MBBS",
         "note": "Maharashtra CET. Government medical college for tier-2 Maharashtra cities."},
        {"name": "Saveetha Medical College", "location": "Chennai, Tamil Nadu", "type": "Deemed Private",
         "min_score": 50, "max_score": 65, "fee_lpa": 20, "avg_package": 6,
         "ranking": "Private Medical", "speciality": "MBBS",
         "note": "NEET 50+. High fees but decent facilities. NRI quota available."},
        {"name": "Vinayaka Mission's Medical College", "location": "Salem/Karaikal, Tamil Nadu", "type": "Deemed Private",
         "min_score": 45, "max_score": 60, "fee_lpa": 18, "avg_package": 5,
         "ranking": "Private Medical", "speciality": "MBBS",
         "note": "NEET 45+. Lower cutoff private medical college. Check accreditation and hospital."},
    ],

    "law": [
        {"name": "NLU Delhi (National Law University)", "location": "New Delhi", "type": "Government (NLU)",
         "min_score": 97, "max_score": 100, "fee_lpa": 1.8, "avg_package": 18,
         "ranking": "NIRF #1 Law", "speciality": "All law areas + IPR + Constitutional",
         "note": "AILET exam (separate from CLAT). Only 80 seats. Best placement record — Cyril Amarchand, AZB hire here."},
        {"name": "NLSIU Bangalore", "location": "Bangalore, Karnataka", "type": "Government (NLU)",
         "min_score": 96, "max_score": 100, "fee_lpa": 1.6, "avg_package": 17,
         "ranking": "NIRF #2 Law", "speciality": "Constitutional, Corporate, Environmental Law",
         "note": "CLAT top 100. First NLU established in India. Strong alumni network in Supreme Court and Big Law."},
        {"name": "NALSAR Hyderabad", "location": "Hyderabad, Telangana", "type": "Government (NLU)",
         "min_score": 94, "max_score": 98, "fee_lpa": 1.5, "avg_package": 15,
         "ranking": "NIRF Top 5 Law", "speciality": "Corporate, IP, International Law",
         "note": "CLAT top 300. Excellent faculty. Hyderabad tech ecosystem good for IPR and in-house roles."},
        {"name": "WBNUJS Kolkata", "location": "Kolkata, West Bengal", "type": "Government (NLU)",
         "min_score": 90, "max_score": 96, "fee_lpa": 1.4, "avg_package": 14,
         "ranking": "NIRF Top 5 Law", "speciality": "International Law, Corporate, Criminal",
         "note": "CLAT top 500. Strong in East India. Good placements in Kolkata + Delhi firms."},
        {"name": "NLU Jodhpur (MNLU)", "location": "Jodhpur, Rajasthan", "type": "Government (NLU)",
         "min_score": 87, "max_score": 94, "fee_lpa": 1.4, "avg_package": 12,
         "ranking": "NIRF Top 10 Law", "speciality": "Business Law, Criminal, Commercial",
         "note": "CLAT top 700. Good mid-tier NLU. Placement improving year-on-year."},
        {"name": "RGNUL Punjab", "location": "Patiala, Punjab", "type": "Government (NLU)",
         "min_score": 80, "max_score": 90, "fee_lpa": 1.3, "avg_package": 9,
         "ranking": "Top 15 Law", "speciality": "Business Law, ADR",
         "note": "CLAT 1200+. Good value NLU with improving placements. North India coverage."},
        {"name": "HNLU Raipur", "location": "Raipur, Chhattisgarh", "type": "Government (NLU)",
         "min_score": 77, "max_score": 87, "fee_lpa": 1.3, "avg_package": 8,
         "ranking": "Top 20 Law", "speciality": "General Law",
         "note": "CLAT 1500+. Newer NLU. Good for students in central India."},
        {"name": "Symbiosis Law School (SLS Pune)", "location": "Pune, Maharashtra", "type": "Deemed Private",
         "min_score": 72, "max_score": 88, "fee_lpa": 4.5, "avg_package": 8,
         "ranking": "Top Private Law", "speciality": "Corporate, International Law",
         "note": "SLAT exam. Top private law school. Good placements in Pune/Mumbai firms and in-house roles."},
        {"name": "Jindal Global Law School (JGLS)", "location": "Sonipat, Haryana", "type": "Private University",
         "min_score": 75, "max_score": 93, "fee_lpa": 12, "avg_package": 10,
         "ranking": "QS World Top 100 Law", "speciality": "International Law, Human Rights, LLM",
         "note": "JGU entrance. World-class for international law. Very high fee. Good for those targeting international careers."},
        {"name": "Christ University (Law)", "location": "Bangalore, Karnataka", "type": "Deemed Private",
         "min_score": 65, "max_score": 80, "fee_lpa": 3.5, "avg_package": 6,
         "ranking": "Top Private Karnataka", "speciality": "Corporate, Criminal Law",
         "note": "Christ entrance test. Good private option in Bangalore for legal careers in tech companies."},
        {"name": "Amity Law School", "location": "Delhi/Noida/Mumbai", "type": "Private University",
         "min_score": 55, "max_score": 75, "fee_lpa": 3.8, "avg_package": 5,
         "ranking": "Private Mid-tier", "speciality": "General Law",
         "note": "Amity entrance. Multiple campuses. Good infrastructure. Tier-2 option for law careers."},
        {"name": "Government Law College Mumbai", "location": "Mumbai, Maharashtra", "type": "Government State",
         "min_score": 62, "max_score": 80, "fee_lpa": 0.3, "avg_package": 5,
         "ranking": "Heritage Institution", "speciality": "General Law, Litigation",
         "note": "MH-CET Law exam. Asia's oldest law college (1855). Very affordable. Strong bar connections in Mumbai High Court."},
        {"name": "Delhi University Faculty of Law", "location": "New Delhi", "type": "Government (DU)",
         "min_score": 68, "max_score": 84, "fee_lpa": 0.5, "avg_package": 5,
         "ranking": "DU Top", "speciality": "General Law + Constitutional",
         "note": "CUET exam. Campus Law Centre DU. SC proximity + affordable. Strong litigation career path."},
    ],

    "business": [
        {"name": "IIM Ahmedabad", "location": "Ahmedabad, Gujarat", "type": "Government (IIM)",
         "min_score": 99, "max_score": 100, "fee_lpa": 34, "avg_package": 34,
         "ranking": "NIRF #1 Management", "speciality": "General Management, Entrepreneurship",
         "note": "CAT 99.5+ + strong profile. Average package ₹34L (2024). McKinsey/BCG/Goldman hire here most."},
        {"name": "IIM Bangalore", "location": "Bangalore, Karnataka", "type": "Government (IIM)",
         "min_score": 99, "max_score": 100, "fee_lpa": 33, "avg_package": 33,
         "ranking": "NIRF #2 Management", "speciality": "Strategy, Entrepreneurship, Tech+Mgmt",
         "note": "CAT 99+ percentile. Best for tech-business combo. Bangalore ecosystem advantage."},
        {"name": "IIM Calcutta", "location": "Kolkata, West Bengal", "type": "Government (IIM)",
         "min_score": 98, "max_score": 100, "fee_lpa": 31, "avg_package": 31,
         "ranking": "NIRF #3 Management", "speciality": "Finance, Analytics, Operations",
         "note": "CAT 99+ percentile. Best for finance and Wall Street connections."},
        {"name": "FMS Delhi", "location": "New Delhi", "type": "Government (DU)",
         "min_score": 98, "max_score": 100, "fee_lpa": 0.2, "avg_package": 28,
         "ranking": "NIRF Top 5 Management", "speciality": "General Management",
         "note": "CAT 98.5+ percentile. ₹20,000 TOTAL fee for 2-year MBA. Best ROI MBA in India. Average pkg ₹28L."},
        {"name": "IIM Lucknow", "location": "Lucknow, UP", "type": "Government (IIM)",
         "min_score": 96, "max_score": 99, "fee_lpa": 22, "avg_package": 24,
         "ranking": "NIRF Top 5", "speciality": "Agri Business, FMCG, General Management",
         "note": "CAT 97+ percentile. Strong FMCG (HUL, Nestle, P&G) placements."},
        {"name": "XLRI Jamshedpur", "location": "Jamshedpur, Jharkhand", "type": "Private (Jesuit)",
         "min_score": 95, "max_score": 99, "fee_lpa": 28, "avg_package": 28,
         "ranking": "NIRF Top 10 Management", "speciality": "HRM (best in India), BM",
         "note": "XAT exam. India's best HR Management program. Business Management also excellent."},
        {"name": "MDI Gurgaon", "location": "Gurgaon, Haryana", "type": "Government Aided",
         "min_score": 93, "max_score": 97, "fee_lpa": 22, "avg_package": 23,
         "ranking": "NIRF Top 10", "speciality": "General Management, HR",
         "note": "CAT 94+ percentile. Delhi NCR location = great industry exposure."},
        {"name": "SP Jain Mumbai", "location": "Mumbai, Maharashtra", "type": "Private",
         "min_score": 88, "max_score": 95, "fee_lpa": 23, "avg_package": 20,
         "ranking": "NIRF Top 15", "speciality": "Finance, Marketing, BFSI",
         "note": "SPJAT exam. Mumbai location = best for BFSI, investment banking placements."},
        {"name": "NMIMS Mumbai (PGDM)", "location": "Mumbai, Maharashtra", "type": "Deemed Private",
         "min_score": 85, "max_score": 94, "fee_lpa": 24, "avg_package": 18,
         "ranking": "NIRF Top 20", "speciality": "Finance, Pharma Management",
         "note": "NMAT exam. Strong for finance and pharma management. Mumbai advantage."},
        {"name": "IIM Kozhikode", "location": "Kozhikode, Kerala", "type": "Government (IIM)",
         "min_score": 94, "max_score": 98, "fee_lpa": 20, "avg_package": 22,
         "ranking": "NIRF Top 10", "speciality": "General Management, Digital Business",
         "note": "CAT 95+ percentile. Beautiful campus. Growing placements year on year."},
        {"name": "IIM Shillong", "location": "Shillong, Meghalaya", "type": "Government (IIM)",
         "min_score": 88, "max_score": 94, "fee_lpa": 16, "avg_package": 17,
         "ranking": "NIRF Top 25", "speciality": "Sustainable Management",
         "note": "CAT 90+ percentile. Unique sustainable management focus. Good value IIM."},
        {"name": "Symbiosis SIBM Pune", "location": "Pune, Maharashtra", "type": "Deemed Private",
         "min_score": 80, "max_score": 92, "fee_lpa": 18, "avg_package": 14,
         "ranking": "NIRF Top 25", "speciality": "General Management, Operations",
         "note": "SNAP exam. Good option for Maharashtra students. Decent industry connections."},
        {"name": "MICA Ahmedabad", "location": "Ahmedabad, Gujarat", "type": "Deemed Private",
         "min_score": 78, "max_score": 90, "fee_lpa": 19, "avg_package": 15,
         "ranking": "Top 20 Specialised", "speciality": "Marketing & Communication (best in India)",
         "note": "MICAT + CAT/XAT. India's best marketing management program. FMCG, ad agencies love MICA grads."},
        {"name": "TAPMI Manipal", "location": "Manipal, Karnataka", "type": "Private",
         "min_score": 72, "max_score": 85, "fee_lpa": 16, "avg_package": 11,
         "ranking": "NIRF Top 50", "speciality": "Finance, BKFS (Banking)",
         "note": "CAT/XAT 70+. Good BFSI placements. Manipal healthcare + finance network."},
        {"name": "IIM Bodh Gaya / Sirmaur / Sambalpur", "location": "Multiple Locations", "type": "Government (IIM)",
         "min_score": 78, "max_score": 88, "fee_lpa": 12, "avg_package": 12,
         "ranking": "Newer IIMs", "speciality": "General Management",
         "note": "CAT 80+ percentile. New IIMs with IIM brand but more accessible. Good ROI."},
    ],
}


def get_all_colleges_for_score(field: str, score: float) -> dict:
    """
    Extended version that combines base COLLEGES with ADDITIONAL_COLLEGES.
    Returns reach/match/safe buckets.
    """
    field_key = field.lower().replace(' ', '_')

    # Combine base + additional
    base     = COLLEGES.get(field_key, [])
    extra    = ADDITIONAL_COLLEGES.get(field_key, [])
    combined = base + extra

    if not combined:
        return {'reach': [], 'match': [], 'safe': [], 'score': score, 'field': field}

    norm_score = normalize_score(field, score)

    sorted_cols = sorted(combined, key=lambda x: x['min_score'], reverse=True)

    reach, match, safe = [], [], []
    for c in sorted_cols:
        ms = c['min_score']
        if ms > norm_score + 1:
            if ms <= norm_score + 20:
                reach.append(c)
        elif ms >= norm_score - 8:
            match.append(c)
        else:
            safe.append(c)

    if not reach:
        reach = [c for c in sorted_cols if c['min_score'] > norm_score][:4]
    if not match:
        match = sorted(combined, key=lambda x: abs(x['min_score'] - norm_score))[:5]
    if not safe:
        safe = sorted(combined, key=lambda x: x['min_score'])[:5]

    reach_names = {c['name'] for c in reach}
    match       = [c for c in match if c['name'] not in reach_names]
    match_names = {c['name'] for c in match} | reach_names
    safe        = [c for c in safe if c['name'] not in match_names]

    # Deduplicate within each bucket
    seen = set()
    def dedup(lst):
        result = []
        for c in lst:
            if c['name'] not in seen:
                seen.add(c['name']); result.append(c)
        return result

    return {
        'reach': dedup(reach)[:5],
        'match': dedup(match)[:6],
        'safe':  dedup(safe)[:6],
        'score': norm_score,
        'field': field,
        'note':  _score_note(field_key, score, norm_score),
    }
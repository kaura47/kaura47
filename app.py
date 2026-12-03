
from flask import Flask, render_template, send_from_directory

app = Flask(__name__)

cv_data = {
    "name": "MUSA KAURA IBRAHIM",
    "short_name": "MUSA K. IBRAHIM",
    "tagline": "Accounting & Finance Professional | Aspiring Data Analyst & Cybersecurity Enthusiast",
    "badges": [
        "HND Accountancy",
        "Nigerian Army Personnel",
        "Cybersecurity Trainee",
        "Future Data Scientist"
    ],
    "summary": (
        "Disciplined and detail-oriented Accounting graduate (HND) with active service experience "
        "in the Nigerian Army, bringing strong integrity, analytical rigor, and operational accountability. "
        "Currently bridging traditional financial management with modern digital technologies through "
        "foundational training in computer networking and basic Cybersecurity, with a strategic focus on transitioning into Data Science "
        "and Financial Data Analysis."
    ),
    "skills": {
        "accounting": [
            "Financial Reporting & Analysis",
            "Auditing Principles",
            "Bookkeeping & Ledger Management",
            "Budget Planning & Control",
            "Cost & Management Accounting",
            "Computer Networking & IT Fundamentals"
        ],
        "tech": [
            "Cybersecurity Fundamentals (In Progress)",
            "Python (Flask) & HTML5/CSS3 Basics",
            "Computer Operations & Digital Literacy",
            "Data Analysis & Data Science (Next Milestone)"
        ],
        "leadership": [
            "Integrity & Accountability",
            "Operational Discipline",
            "Strategic Planning",
            "Adaptability & Continuous Learning",
            "Teamwork Under Pressure"
        ]
    },
    "experience": [
        {
            "role": "Personnel / Service Member",
            "organization": "Nigerian Army",
            "period": "2019 – Present",
            "highlights": [
                "Demonstrated high levels of discipline, teamwork, and operational readiness in structured, high-accountability environments.",
                "Successfully balanced active military duties with advanced academic pursuits, earning formal release for higher education in Accountancy.",
                "Upheld strict adherence to organizational protocols, information security standards, and reporting procedures."
            ]
        }
    ],
    "military_courses": [
        {
            "qualification": "Basic Cybersecurity Course",
            "institution": "[nigerian Army cyberwarefare school Abuja (NACWS)]",
            "year": "2026",
            "details": "Building foundational knowledge in digital security, threat awareness, system protection, and modern computing environments."
        },
        {
            "qualification": "Basic Computer Networking course & IT Fundamentals",
            "institution": "[nigerian Army school of signals(CNCYiii) lagos (NASS)]",
            "year": "2025",
            "details": "Developing essential skills in computer networks, hardware, and fundamental IT concepts."
        }
    ],
    "civil_education": [
        {
            "qualification": "Higher National Diploma (HND) in Accountancy",
            "institution": "Nigerian Army College of Environmental Science and Technology (NACEST), Makurdi, Benue State",
            "year": "2024",
            "details": "Completed advanced coursework in financial accounting, taxation, auditing, and public/corporate financial management, cost management accounting."
        },
        {
            "qualification": "National Diploma (ND) in Accountancy",
            "institution": "Abdu Gusau Polytechnic, Talata Mafara, Zamfara State",
            "year": "2018",
            "details": "Built foundational expertise in accounting principles, economics, and business mathematics."
        },
        {
            "qualification": "Secondary & Primary Education",
            "institution": "Command Secondary School, Kaduna State • Gusau Model Primary School, Zamfara State",
            "year": "Foundation",
            "details": "Obtained Senior Secondary Certificate Examination (SSCE) and First School Leaving Certificate (FSLC)."
        }
    ],
    "roadmap": [
        {
            "phase": "Phase 1 • Current",
            "title": "Cybersecurity & Web Foundations",
            "description": "Mastering core computing concepts, Python web basics, and digital security hygiene to establish a strong technical base."
        },
        {
            "phase": "Phase 2 • Next Step",
            "title": "Data Analysis & Data Science",
            "description": "Combining my HND in Accountancy with modern Python data analytics tools to drive data-informed financial insights and digital auditing."
        }
    ],
    "projects": [
        {
            "status": "In Progress",
            "title": "Cybersecurity Foundations Lab",
            "description": "Hands-on practice exploring digital security, threat awareness, system protection, and responsible computing.",
            "tags": ["Cybersecurity", "Security Basics", "Linux"]
        },
        {
            "status": "Learning Project",
            "title": "Financial Data Analysis",
            "description": "Using Python and structured datasets to practice financial reporting, trend analysis, and data-driven insights.",
            "tags": ["Python", "Data Analysis", "Accounting"]
        },
        {
            "status": "Live",
            "title": "Personal Portfolio Website",
            "description": "A responsive professional portfolio built to present skills, experience, education, and career goals.",
            "tags": ["HTML", "CSS", "Flask"]
        }
    ],
    "contact": {
        "location": "Kaduna / Zamfara State, Nigeria",
        "email": "[ibrahimmusakaura012@gmail.com]",
        "phone": "[+234 8135 393 747]",
    }
}

@app.route("/")
def home():
    return render_template("index.html", cv=cv_data)

@app.route("/pic.jpeg")
def profile_photo():
    return send_from_directory(app.root_path, "pic.jpeg")


@app.route("/portfolio.css")
def portfolio_stylesheet():
    return send_from_directory(app.root_path, "portfolio.css")


if __name__ == "__main__":
    app.run(debug=True)
from flask import Blueprint, render_template, request
import pickle

career_bp = Blueprint("career", __name__, url_prefix="/career")

# Load trained ML model
model = pickle.load(open("model/career_model.pkl", "rb"))

# RULE-BASED CAREER SUMMARIES
career_summary = {
    "AI ML Specialist": {
        "description": "An AI/ML Specialist develops intelligent systems that can learn from data and improve automatically. They design and train machine learning models to recognize patterns, make predictions, and automate complex tasks. These professionals often work with tools like Python, TensorFlow, and PyTorch to build AI-powered applications.",
        "why": "Your analytical thinking and technical skill combination aligns with AI-driven roles.",
        "skills": "Python, Machine Learning, Statistics, Data Analysis",
        "future": "ML Engineer, AI Researcher, Data Scientist"
    },
    
      "Data Scientist": {
        "description": "A Data Scientist analyzes large amounts of structured and unstructured data to find patterns, trends, and insights. They use statistical methods, machine learning, and programming languages like Python or R to build predictive models. Their work helps organizations make data-driven decisions and improve business strategies.",
        "why": "Your data handling, analytical, and problem-solving skills support this role.",
        "skills": "Python, Data Analysis, Statistics, Visualization",
        "future": "Senior Data Scientist, ML Engineer"
    },

    "Software Developer": {
        "description": "A Software Developer designs, builds, and maintains software applications and systems. They use programming languages such as Python, Java, C++, or JavaScript to create efficient and scalable solutions. Their work involves writing code, testing applications, fixing bugs, and improving software performance. Software developers play a key role in developing websites, mobile apps, and enterprise systems.",
        "why": "Your programming and software development skills strongly match this career.",
        "skills": "Programming, Algorithms, Software Engineering",
        "future": "Senior Developer, Software Architect"
    },

    "Software tester": {
        "description": "A Software Tester is responsible for evaluating software applications to ensure they work correctly and meet quality standards. They identify bugs, errors, and performance issues by running different types of tests such as manual and automated testing. Software testers work closely with developers to improve product reliability and user experience. Their role helps ensure that software is stable, secure, and ready for release.",
        "why": "Your attention to detail and troubleshooting skills align with testing roles.",
        "skills": "Testing Tools, Bug Tracking, Analytical Skills",
        "future": "QA Lead, Automation Engineer"
    },

    "Application Support Engineer": {
        "description": "An Application Support Engineer is responsible for maintaining and supporting software applications used within an organization. They troubleshoot technical issues, monitor system performance, and ensure applications run smoothly for users. They work closely with development and IT teams to resolve problems, perform updates, and improve system reliability. Their role helps ensure minimal downtime and efficient operation of business applications.",
        "why": "Your troubleshooting and communication skills suit support-oriented roles.",
        "skills": "Problem Solving, SQL, System Monitoring",
        "future": "DevOps Engineer, System Analyst"
    },

    "Helpdesk Engineer": {
        "description": "A Helpdesk Engineer handles technical issues and provides user support.",
        "why": "Your communication and basic technical skills fit customer support roles.",
        "skills": "Customer Support, Networking Basics, Communication",
        "future": "System Administrator, IT Support Specialist"
    },

    "Customer Service Executive": {
        "description": "A Customer Service Executive assists users and resolves service-related issues.",
        "why": "Your interpersonal and communication skills indicate customer-facing strengths.",
        "skills": "Communication, Problem Solving, Customer Handling",
        "future": "Customer Success Manager"
    },

    "Database Administrator": {
        "description": "A Database Administrator manages and secures organizational databases.",
        "why": "Your database knowledge and attention to data integrity suit this role.",
        "skills": "SQL, Database Design, Backup & Recovery",
        "future": "Data Architect, Senior DBA"
    },

    "Networking Engineer": {
        "description": "A Networking Engineer designs and manages computer networks.",
        "why": "Your networking and infrastructure understanding supports this role.",
        "skills": "Networking, Routing, Switching",
        "future": "Network Architect, Cloud Engineer"
    },

    "Cyber Security Specialist": {
        "description": "A Cyber Security Specialist protects systems from cyber threats.",
        "why": "Your security awareness and analytical mindset fit cybersecurity roles.",
        "skills": "Cyber Security, Ethical Hacking, Risk Analysis",
        "future": "Security Analyst, Cyber Security Architect"
    },

    "Information Security Specialist": {
        "description": "An Information Security Specialist ensures data confidentiality and system safety.",
        "why": "Your understanding of security principles supports this role.",
        "skills": "Information Security, Compliance, Risk Management",
        "future": "Security Manager, CISO"
    },

    "Hardware Engineer": {
        "description": "A Hardware Engineer designs and tests physical computing components.",
        "why": "Your computer architecture and hardware fundamentals suit this career.",
        "skills": "Computer Architecture, Hardware Design",
        "future": "Embedded Systems Engineer"
    },

    "Project Manager": {
        "description": "A Project Manager plans and manages projects to ensure timely delivery.",
        "why": "Your leadership and project management skills align with this role.",
        "skills": "Project Planning, Team Management, Communication",
        "future": "Program Manager, Product Manager"
    },

    "Business Analyst": {
        "description": "A Business Analyst bridges business needs with technical solutions.",
        "why": "Your analytical thinking and business understanding support this role.",
        "skills": "Business Analysis, Communication, Documentation",
        "future": "Product Owner, Business Consultant"
    },

    "Technical Writer": {
        "description": "A Technical Writer creates documentation for technical systems and products.",
        "why": "Your communication and technical understanding fit documentation roles.",
        "skills": "Technical Writing, Documentation Tools",
        "future": "Documentation Lead, Content Strategist"
    },

    "API Specialist": {
        "description": "An API Specialist designs and manages application programming interfaces.",
        "why": "Your software and integration skills align with API development.",
        "skills": "APIs, Backend Development, Integration",
        "future": "Backend Developer, Integration Architect"
    },

    "Graphics Designer": {
        "description": "A Graphics Designer creates visual content for digital platforms.",
        "why": "Your creativity and design skills suit visual design roles.",
        "skills": "Graphic Design, UI/UX, Creativity",
        "future": "UI/UX Designer, Creative Director"
    }
}

@career_bp.route("/")
def home():
    return render_template("index.html")

@career_bp.route("/predict", methods=["POST"])
def predict():
    features = [
        int(request.form["Database Fundamentals"]),
        int(request.form["Computer Architecture"]),
        int(request.form["Distributed Computing Systems"]),
        int(request.form["Cyber Security"]),
        int(request.form["Networking"]),
        int(request.form["Software Development"]),
        int(request.form["Programming Skills"]),
        int(request.form["Project Management"]),
        int(request.form["Computer Forensics Fundamentals"]),
        int(request.form["Technical Communication"]),
        int(request.form["AI ML"]),
        int(request.form["Software Engineering"]),
        int(request.form["Business Analysis"]),
        int(request.form["Communication skills"]),
        int(request.form["Data Science"]),
        int(request.form["Troubleshooting skills"]),
        int(request.form["Graphics Designing"]),
        int(request.form["Openness"]),
        int(request.form["Conscientousness"]),
        int(request.form["Extraversion"]),
        int(request.form["Agreeableness"]),
        int(request.form["Emotional_Range"]),
        int(request.form["Conversation"]),
        int(request.form["Openness to Change"]),
        int(request.form["Hedonism"]),
        int(request.form["Self-enhancement"]),
        int(request.form["Self-transcendence"])
    ]

    prediction = model.predict([features])[0]

    return render_template("result.html", career=prediction)

@career_bp.route("/summary/<career>")
def summary(career):
    summary_data = career_summary.get(career, {
        "description": "Career summary not available.",
        "why": "Based on overall profile.",
        "skills": "N/A",
        "future": "N/A"
    })

    return render_template(
        "summary.html",
        career=career,
        summary=summary_data
    )
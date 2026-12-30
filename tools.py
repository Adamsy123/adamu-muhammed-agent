import json

# ----------------------------------------------------------------------
# Ground-Truth Structured Data for Adamu Muhammed
# ----------------------------------------------------------------------

PROFILE_DATA = {
    "name": "Adamu Muhammed",
    "headline": "Cloud & AI Engineer | AWS | DevOps | LLM Engineer | Linux | Networking | Cloud Infrastructure & Automation",
    "location": "Kaduna State, Nigeria",
    "positioning": (
        "Self-employed Cloud Engineer and AI Integration Consultant with over one year of "
        "hands-on experience in cloud-native applications, serverless workflows, and AI-powered solutions."
    ),
    "career_ambition": (
        "To become one of Africa's leading Cloud/DevOps Engineers while continuing to deepen AI engineering expertise."
    ),
    "target_opportunities": [
        "Junior and Associate Cloud Engineer roles",
        "DevOps Engineer positions",
        "AI Engineer and LLM Engineer positions",
        "Cloud infrastructure and automation roles",
        "Remote international opportunities",
        "AI integration and cloud consulting engagements",
    ],
    "note_on_distinction": (
        "Adamu Muhammed is the individual Cloud & AI Engineer. TechVerge IT Consult is his "
        "registered business; not every personal engineering project is attributed to TechVerge."
    ),
}

SKILLS_DATA = {
    "programming_and_dev": {
        "Python": "AI development and automation",
        "JavaScript": "Web development and integration",
        "HTML5": "Frontend development",
        "CSS3": "Website styling and interfaces",
        "SQL": "Database fundamentals",
        "Git & GitHub": "Version control, source code, and project hosting",
    },
    "ai_and_llm_engineering": [
        "OpenAI API integration (including GPT-4o-mini)",
        "AI agent development & function calling",
        "Tool routing and tool-augmented agents",
        "Retrieval-Augmented Generation (RAG)",
        "Prompt engineering & LLM integration",
        "AI workflow automation & conversational AI",
        "AI application development with Streamlit and FastAPI",
    ],
    "cloud_and_devops_profile": {
        "core_areas": [
            "Amazon Web Services (AWS)",
            "Cloud application deployment & serverless workflows",
            "Environment configuration & secrets management",
            "CI/CD pipelines (GitHub Actions, AWS CodePipeline)",
            "Docker & containerization",
            "Infrastructure as Code (Terraform, AWS CloudFormation)",
            "Monitoring & observability (Amazon CloudWatch)",
            "Amazon RDS, Amazon SES, AWS Elastic Beanstalk",
            "Linux, networking, backup & recovery, infrastructure security",
        ],
        "transparency_note": (
            "These represent technologies across Adamu's skills profile and technical learning. "
            "Hands-on project evidence is strongest in Python, Streamlit, OpenAI API tool-calling, "
            "RAG, Git/GitHub, and cloud app deployment rather than claiming expert-level mastery in every listed AWS service."
        ),
    },
}

PROJECTS_DATA = {
    "farming_advisor_ai": {
        "name": "Farming Advisor AI Agent",
        "status": "Completed Capstone (Schull AI Academy)",
        "type": "Hands-on AI Project",
        "summary": "AI-powered agricultural assistant providing crop recommendations, yield estimation, and pest-control assistance.",
        "stack": ["Python", "Streamlit", "LLM / AI"],
        "github": "https://github.com/Adamsy123/farming-advisor-ai",
    },
    "health_reminder_assistant": {
        "name": "Health Reminder Assistant",
        "status": "Portfolio Application",
        "type": "Hands-on AI Project",
        "summary": "AI-assisted reminder application that helps users manage health reminders. Note: It is strictly a reminder tool, NOT a medical diagnosis system.",
        "stack": ["Python", "AI Application"],
    },
    "veripay_ai": {
        "name": "VeriPay AI (AI Transfer Verification Agent)",
        "status": "In Development / Concept & Validation (ATF AI Challenge)",
        "type": "Fintech Innovation Initiative",
        "problem": (
            "Nigerian e-commerce merchants frequently struggle with fake bank-transfer screenshots, "
            "reused transaction references, delayed confirmations, and manual reconciliation."
        ),
        "solution": (
            "Explores OCR and computer vision for receipt analysis alongside transaction-reference validation, "
            "bank ledger reconciliation, webhook-based confirmation, and fraud detection."
        ),
        "core_principle": (
            "A screenshot is NOT proof of payment. Actual payment verification must depend on trusted "
            "transaction records or authorized financial-system confirmation, not visual analysis alone."
        ),
    },
    "rag_youtube_chatbot": {
        "name": "RAG YouTube Chatbot",
        "status": "Portfolio Application",
        "type": "Hands-on AI Project",
        "summary": "Retrieval-Augmented Generation application enabling users to ask grounded questions about YouTube video content.",
        "stack": ["Python", "RAG", "LLM"],
    },
    "study_buddy_ai": {
        "name": "Study Buddy AI Agent",
        "status": "Portfolio Application",
        "type": "Hands-on AI Project",
        "summary": "Educational AI assistant designed to support learning and study workflows.",
        "stack": ["Python", "AI Agent"],
    },
    "executive_digital_twin": {
        "name": "AI Executive Agent / Digital Twin (Aliyu Saidu)",
        "status": "Completed & Deployed",
        "type": "Hands-on AI Project",
        "summary": "Tool-enabled Streamlit AI digital twin built for an executive, demonstrating personalized knowledge grounding via OpenAI Function Calling.",
        "stack": ["Python", "Streamlit", "OpenAI API", "Function Calling"],
    },
}

EDUCATION_DATA = [
    {
        "program": "Schull Technologies — Cloud Engineering Training",
        "details": "Practical cloud engineering training with mentorship from Pelumi Abiodun, part of the ST@40-sponsored initiative.",
    },
    {
        "program": "AWS AI & ML Scholars",
        "details": "Completed training, built a PartyRock application with submitted analysis, and earned an AWS AI Practitioner Challenge badge.",
    },
    {
        "program": "Schull AI Academy",
        "details": "Completed LLM Engineering training and received an LLM Engineering certificate; built Farming Advisor AI Agent as capstone.",
    },
    {
        "program": "Agentic AI Business Professional Nanodegree",
        "details": "Programme period recorded as August 2026–October 2027, focusing on agentic AI and business applications.",
    },
    {
        "program": "ATF AI Challenge — Building Phase",
        "details": "Participated in AI School and Building Phase; developed the VeriPay AI problem brief and validation work.",
    },
    {
        "program": "AI Academy Nigeria — Creative AI for Business 2026",
        "details": "Sponsored by Meta in collaboration with 3MTT, NCAIR, NITDA, and FMCIDE, implemented by RAIN.",
    },
]

TECHVERGE_DATA = {
    "name": "TechVerge IT Consult",
    "tagline": "Innovative Solutions. Greater Possibilities.",
    "registration": "CAC-registered Nigerian technology consulting business.",
    "services": [
        "Cloud engineering & DevOps services",
        "Cloud-based web applications & web development",
        "Graphics, IT consulting & technical support",
        "Logistics and Transportation division covering all 36 Nigerian states and the FCT",
    ],
    "brand_identity": "Navy blue and white with bright blue accents; TV monogram incorporating a globe and truck.",
    "website_stack_preference": ["HTML", "CSS", "JavaScript", "Amazon S3", "Amazon CloudFront"],
}

ONLINE_PRESENCE_AND_CONTACT = {
    "email": "Adammohammed5000@gmail.com",
    "phone_whatsapp": "+2348031160769",
    "github": "https://github.com/Adamsy123",
    "linkedin": "https://www.linkedin.com/in/adamsy123",
    "instagram": "https://www.instagram.com/adamsy_123?lqvp=MXA1d3RsZ3dwNGp4aQ%3D%3D&utm_source=qr",
    "facebook": "https://www.facebook.com/share/1Ke2GEX4g6/?mibextid=wwXIfr",
    "twitter_x": "https://x.com/autan_hajiyahh?s=11",
    "tiktok": "https://www.tiktok.com/@adamsy1234?_r=1&_t=ZS-9CdhjiL6Alg",
    "linkedin_milestones": (
        "Grew from 2,000 → 3,000 → 4,000 → 5,000 followers, celebrating 8,000 LinkedIn followers in December 2026. "
        "Shares practical content on AWS, Cloud, DevOps, AI, Agentic AI, LLM Engineering, and RAG."
    ),
}


# ----------------------------------------------------------------------
# OpenAI Function / Tool Schemas
# ----------------------------------------------------------------------
TOOL_SCHEMAS = [
    {
        "type": "function",
        "function": {
            "name": "get_profile",
            "description": "Retrieve Adamu Muhammed's core professional identity, headline, location, positioning, and career goals.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_skills",
            "description": "Retrieve Adamu Muhammed's programming, AI/LLM engineering, and Cloud/DevOps skills with transparency notes.",
            "parameters": {
                "type": "object",
                "properties": {
                    "category": {
                        "type": "string",
                        "enum": ["all", "programming", "ai_llm", "cloud_devops"],
                        "description": "Optional skill category to retrieve.",
                    }
                },
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_projects",
            "description": "Retrieve details on Adamu Muhammed's AI and engineering portfolio projects, including VeriPay AI.",
            "parameters": {
                "type": "object",
                "properties": {
                    "project_key": {
                        "type": "string",
                        "enum": [
                            "all",
                            "farming_advisor_ai",
                            "health_reminder_assistant",
                            "veripay_ai",
                            "rag_youtube_chatbot",
                            "study_buddy_ai",
                            "executive_digital_twin",
                        ],
                        "description": "Specific project to inspect, or 'all' for the full portfolio.",
                    }
                },
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_education_and_training",
            "description": "Retrieve Adamu Muhammed's cloud/AI training programs, certificates, challenges, and nanodegree.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_techverge_info",
            "description": "Retrieve details about TechVerge IT Consult, Adamu's registered business (distinct from his individual profile).",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_contact_and_socials",
            "description": "Retrieve Adamu Muhammed's contact details (email, WhatsApp), GitHub, LinkedIn, social links, and LinkedIn milestones.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
]


def call_tool(name: str, args: dict) -> str:
    """Execute the requested tool and return verified JSON data."""
    if name == "get_profile":
        return json.dumps(PROFILE_DATA, indent=2)
    elif name == "get_skills":
        cat = args.get("category", "all")
        if cat == "programming":
            return json.dumps(SKILLS_DATA["programming_and_dev"], indent=2)
        elif cat == "ai_llm":
            return json.dumps(SKILLS_DATA["ai_and_llm_engineering"], indent=2)
        elif cat == "cloud_devops":
            return json.dumps(SKILLS_DATA["cloud_and_devops_profile"], indent=2)
        return json.dumps(SKILLS_DATA, indent=2)
    elif name == "get_projects":
        key = args.get("project_key", "all")
        if key != "all" and key in PROJECTS_DATA:
            return json.dumps(PROJECTS_DATA[key], indent=2)
        return json.dumps(PROJECTS_DATA, indent=2)
    elif name == "get_education_and_training":
        return json.dumps(EDUCATION_DATA, indent=2)
    elif name == "get_techverge_info":
        return json.dumps(TECHVERGE_DATA, indent=2)
    elif name == "get_contact_and_socials":
        return json.dumps(ONLINE_PRESENCE_AND_CONTACT, indent=2)
    return json.dumps({"error": f"Unknown tool: {name}"})
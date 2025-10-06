from flask import Flask, render_template, request, jsonify
import json
import os

app = Flask(__name__)

# Sample portfolio data
PORTFOLIO_DATA = {
    "personal_info": {
        "name": "Sarang",
        "title": "Full Stack Developer",
        "email": "sarangnaik1109@gmail.com",
        "location": "India",
        "bio": "Passionate developer with expertise in Python and modern web technologies. I love creating innovative solutions and learning new technologies.",
        "social_links": {
            "github": "https://github.com/Sarang28Naik",
            "linkedin": "https://www.linkedin.com/in/sarang-naik",
            "twitter": "https://x.com/SarangNaik_Dev"
        }
    },
    "skills": [
        {"name": "Python", "level": 85},
        {"name": "JavaScript", "level": 85},
        {"name": "Flask/Django", "level": 69},
        {"name": "HTML/CSS", "level": 90},
        {"name": "Gen AI", "level": 95},
        {"name": "Git", "level": 80}
    ],
    "projects": [
        {
            "id": 1,
            "title": "website for music band",
            "description": "Breakthrough Band Website – A responsive, visually engaging site for a Goa-based music band, built with HTML, CSS, JavaScript and deployed on Netlify, featuring About, testimonials,  performance showcases and a page to contact.",
            "technologies": ["html", "css", "netify"],
            "image": "project1.jpg",
            "github_url": "https://github.com/Sarang28Naik/sushi-band/tree/main",
            "live_url": "https://breakthroughgoa.netlify.app"
        },
        {
            "id": 2,
            "title": "Ai conversation bot",
            "description": "A smart chatbot that automates form collection and job-related processes. It interacts naturally with users, gathers structured information, and outputs it as JSON, making it ideal for recruitment, data collection, and workflow automation. Built with Python, Streamlit, and Hugging Face API, it demonstrates advanced AI integration, customizable logic, and a seamless user experience.",
            "technologies": ["Python", "Streamlit", "Hugging face", "Json"],
            "image": "project2.jpg",
            "github_url": "https://github.com/Sarang28Naik/A-I-recruiter",
            "live_url": "https://sarang28naik-a-i-recruiter-streamlit-app-qnialf.streamlit.app"
        }
    ],
    
    "education": [
        {
            "degree": "Bachelor of computer application",
            "school": "Goa Multy-Faculty",
            "year": "2022-2025",
            "description": "Graduated with Bachelor degree, focused on software engineering and web development."
        }
    ]
}

# JSON file to store contact form submissions
CONTACTS_FILE = 'contacts.json'

def load_contacts():
    if os.path.exists(CONTACTS_FILE):
        with open(CONTACTS_FILE, 'r') as f:
            return json.load(f)
    return []

def save_contacts(contacts):
    with open(CONTACTS_FILE, 'w') as f:
        json.dump(contacts, f, indent=4)

@app.route('/')
def home():
    return render_template('index.html', data=PORTFOLIO_DATA)

@app.route('/about')
def about():
    return render_template('about.html', data=PORTFOLIO_DATA)

@app.route('/projects')
def projects():
    return render_template('projects.html', data=PORTFOLIO_DATA)

@app.route('/contact')
def contact():
    return render_template('contact.html', data=PORTFOLIO_DATA)

@app.route('/api/projects')
def api_projects():
    return jsonify(PORTFOLIO_DATA['projects'])

@app.route('/api/skills')
def api_skills():
    return jsonify(PORTFOLIO_DATA['skills'])

@app.route('/contact', methods=['POST'])
def handle_contact():
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')
    message = data.get('message')
    
    # Add timestamp for reference
    submission = {
        'name': name,
        'email': email,
        'message': message,
        'timestamp': json.dumps({'date': '2025-10-06'}),  # Use current date as per context; in production, use datetime.now().isoformat()
        'subject': data.get('subject', '')  # Include subject if provided
    }
    
    # Load existing contacts
    contacts = load_contacts()
    contacts.append(submission)
    save_contacts(contacts)
    
    # Here you would typically save to database or send email
    # For now, we'll just return a success response
    return jsonify({
        'success': True,
        'message': 'Thank you for your message! I\'ll get back to you soon.'
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
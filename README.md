# Portfolio Website

A modern, responsive portfolio website built with Python Flask. This portfolio showcases your skills, projects, and experience with a beautiful, mobile-friendly design.

## Features

- **Responsive Design**: Works perfectly on desktop, tablet, and mobile devices
- **Modern UI**: Clean, professional design with smooth animations
- **Interactive Elements**: Dynamic skill bars, project filters, and contact form
- **Multiple Pages**: Home, About, Projects, and Contact pages
- **Contact Form**: Functional contact form with validation
- **SEO Friendly**: Proper meta tags and semantic HTML structure

## Pages

1. **Home**: Hero section, skills overview, featured projects, and experience timeline
2. **About**: Personal information, detailed skills, and education
3. **Projects**: Project showcase with filtering capabilities
4. **Contact**: Contact information and working contact form

## Technologies Used

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Styling**: Custom CSS with Flexbox and Grid
- **Icons**: Font Awesome
- **Fonts**: Google Fonts (Inter)

## Installation & Setup

1. **Clone or download** this repository to your local machine

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   python app.py
   ```

4. **Open your browser** and navigate to `http://localhost:5000`

## Customization

### Personal Information
Edit the `PORTFOLIO_DATA` dictionary in `app.py` to customize:
- Personal details (name, title, bio, contact info)
- Social media links
- Skills and proficiency levels
- Projects and descriptions
- Work experience
- Education

### Styling
- Modify `static/css/style.css` to change colors, fonts, and layout
- The color scheme uses a purple gradient theme that can be easily customized
- All colors are defined as CSS custom properties for easy theming

### Content
- Update project information in the `projects` array
- Modify the skills list and proficiency levels
- Add or remove experience entries
- Update education information

## Project Structure

```
portfolio-website/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── templates/            # HTML templates
│   ├── base.html         # Base template
│   ├── index.html        # Home page
│   ├── about.html        # About page
│   ├── projects.html     # Projects page
│   └── contact.html      # Contact page
└── static/              # Static files
    ├── css/
    │   └── style.css     # Main stylesheet
    ├── js/
    │   └── script.js     # JavaScript functionality
    └── images/           # Image assets (add your own)
```

## Deployment

### Local Development
The app runs on `http://localhost:5000` by default in debug mode.

### Production Deployment
For production deployment, consider:
- Using a production WSGI server like Gunicorn
- Setting up environment variables for configuration
- Using a reverse proxy like Nginx
- Deploying to platforms like Heroku, DigitalOcean, or AWS

Example production command:
```bash
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

## License

This project is open source and available under the [MIT License](LICENSE).

## Contributing

Feel free to fork this project and submit pull requests for any improvements.

## Support

If you have any questions or need help customizing your portfolio, please open an issue on GitHub.

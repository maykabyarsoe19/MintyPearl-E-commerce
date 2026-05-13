# maykabyarsoe19

#### Video Demo: <https://youtu.be/SeyvOSI8UIA?si=7sDiAtPqBYt_obwA>  
#### Description:

**Mintypearl project** This is a responsive and accessible E-commerce web application built to showcase full-stack development skills using Flask for backend and HTML, CSS, Bootstrap, and JavaScript for frontend. The application features multiple interconnected pages, including a homepage, product listings, contact form, and user profile, all designed for clarity, usability, and visual appeal.

Interactive elements such as form validation, dynamic content updates, shopping cart functionality, and user-friendly navigation create a seamless shopping experience. The design emphasizes clean layouts, consistent styling, and accessibility best practices, ensuring that all users can navigate and interact with the application effectively.

Through this project, core skills in responsive design, DOM manipulation, frontend and backend integration, and web application architecture are demonstrated, highlighting the ability to build functional, engaging, and user-focused E-commerce platform

### 📁 Project Structure
#### Templates (HTML Views):


- `home.html` – Landing page with navigation and featured content.
- `about.html` – Static page describing the purpose and background of the site.
- `login.html` / `signup.html` – User authentication forms with validation and error feedback.
- `profile.html` / `change_password.html` – User account management pages.
- `cart.html` / `order.html` / `order_update.html` – Shopping cart and order tracking interfaces.
- `shop_items.html` / `add-shop-items.html` / `update_items.html` / `update_item.html` – Item listing and admin item management.
- `admin.html` – Admin dashboard for managing users and inventory.
- `customers.html` – Admin view of registered users.
- `contact.html` – Contact form for user inquiries.You can also preview your .md file by clicking the ‘preview’ icon as explained here: Markdown Preview in vscode. Standard software project READMEs can often run into the thousands or tens of thousands of words in length; yours need not be that long, but should at least be several hundred words that describe things in detail!
- `forms.html` – Reusable form components.
- `search.html` – Search functionality for items or users.
- `base.html` – Master layout template used by all other pages for consistent styling and structure.


### 🎨 Static Assets

#### CSS (`static/css/`)
- `bootstrap.min.css` – Responsive layout and UI components.
- `style.css` – Custom styles for branding and layout.
- `forms.css` – Specific styles for form elements.
- `owl.carousel.min.css`, `all.min.css` – Third-party styles for carousels and icons.

#### JavaScript (`static/js/`)
- `jquery.js` – DOM manipulation and AJAX support.
- `myScript.js` – Custom scripts for cart updates, form validation, and UI interactions.
- `owl.carousel.min.js`, `all.min.js` – Third-party libraries for enhanced UI features.

#### Images (`static/images/`)
- Contains icons, banners, and product images used throughout the site.



### Backend Structure
#### Python:

- `__init__.py` – Initializes the Flask app and sets up configuration, blueprints, and extensions.
- `main.py` – Entry point for running the application locally.
- `views.py` – Contains route handlers for rendering templates and processing user actions.
- `auth.py` – Manages login, signup, logout, and password change logic.
- `admin.py` – Handles admin-specific routes like viewing customers and managing shop items.
- `forms.py` – Defines form classes using Flask-WTF for validation and CSRF protection.
- `models.py` – SQLAlchemy models for users, items, orders, and relationships.

---






### 🎯 Design Decisions

Template Inheritance: All pages extend base.html for consistent layout.

Styling: Bootstrap for responsiveness + custom CSS for branding and accessibility.

Forms: Flask-WTF for validation and CSRF security.

Role Separation: Admin and user views separated for clarity and future role-based access.

Accessibility: ARIA labels, keyboard navigation, and color contrast testing.

### 🔮 Future Improvements

Integrate a backend database to store and manage form submissions.

Implement user authentication to secure the profile page and enable personalized experiences.

Expand the site with additional pages, such as a gallery, blog, or dashboard.

Enhance accessibility further by refining ARIA roles and improving keyboard navigation support.

Introduce animations and transitions for smoother, more engaging UI interactions.

### ✅ Conclusion

The MintyPearl project demonstrates the ability to build a scalable, accessible, and user-focused E-commerce platform using Flask. It includes:

User authentication and profile management.

Dynamic cart functionality.

Admin inventory and user management.

The modular structure, clean UI, and emphasis on accessibility reflect strong full-stack development skills and a thoughtful approach to user experience.
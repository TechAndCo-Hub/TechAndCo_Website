document.addEventListener('DOMContentLoaded', () => {
  const registrationModal = document.getElementById('registrationModal');
  const curriculumModal = document.getElementById('curriculumModal');

  const courseCurriculum = {
    'Frontend Web Development': {
      intro: 'A practical frontend track that covers modern website and web app development.',
      modules: [
        {
          title: 'Module 1: Web Fundamentals (Weeks 1-3)',
          items: ['HTML5 semantic structure & SEO best practices', 'CSS3 styling, box model & typography', 'Modern layouts: flexbox & grid', 'Responsive design & media queries']
        },
        {
          title: 'Module 2: Interactivity with JavaScript (Weeks 4-6)',
          items: ['JavaScript syntax & control flow', 'DOM manipulation & event handling', 'ES6+ features and modules', 'Asynchronous programming with fetch, promises & async/await']
        },
        {
          title: 'Module 3: UI Frameworks & Libraries (Weeks 7-9)',
          items: ['Rapid prototyping with Bootstrap and Tailwind', 'React basics and JSX', 'Component lifecycle & state hooks', 'SPA routing and component design']
        },
        {
          title: 'Module 4: Version Control & Portfolio Project (Weeks 10-12)',
          items: ['Git workflows and GitHub collaboration', 'Consuming REST APIs', 'Deployment to Netlify or Vercel', 'Final responsive web application project']
        }
      ]
    },
    'Backend Web Development': {
      intro: 'Build the server-side systems that power data-driven applications.',
      modules: [
        {
          title: 'Module 1: Programming Logic & OOP (Weeks 1-3)',
          items: ['Core Python / PHP / Node.js Fundamentals', 'Data Structures: Lists, Dictionaries, Arrays, & Objects', 'Object-Oriented Programming (OOP) Principles', 'Error Handling, File I/O, & Debugging']
        },
        {
          title: 'Module 2: Relational & NoSQL Databases (Weeks 4-6)',
          items: ['Database Design, Schemas & Entity-Relationship Modeling', 'SQL Querying (CRUD, Joins, Aggregations) with MySQL/PostgreSQL', 'NoSQL Database Basics with MongoDB', 'Object-Relational Mapping (ORMs)']
        },
        {
          title: 'Module 3: Web Frameworks & REST APIs (Weeks 7-9)',
          items: ['Server Architecture & MVC Pattern (Flask/Django/Express)', 'Designing RESTful Web Services & API Endpoints', 'User Authentication & Authorization (JWT, Sessions, Hashing)', 'Middleware & Middleware Pipelines']
        },
        {
          title: 'Module 4: Security, Deployment & Capstone (Weeks 10-12)',
          items: ['Security Best Practices (CORS, Input Sanitization, Rate Limiting)', 'API Documentation (Swagger / Postman)', 'Cloud Deployment (Render / Heroku / AWS)', 'Capstone: Production-ready API Server with Auth & Database']
        }
      ]
    },
    'Mobile App Development': {
      intro: 'Create mobile applications for Android and iOS using modern cross-platform tools.',
      modules: [
        {
          title: 'Module 1: Language & Mobile Basics (Weeks 1-3)',
          items: ['Dart Programming (for Flutter) / JavaScript & ES6 (for React Native)', 'Mobile UI Paradigms & Cross-Platform Fundamentals', 'Setup & Configuration of Mobile Emulators / Xcode / Android Studio', 'Building Layouts & Basic Screen Navigation']
        },
        {
          title: 'Module 2: Stateful UI & Hardware Integration (Weeks 4-6)',
          items: ['Stateful vs. Stateless Widgets/Components', 'Custom Styling, Forms, Inputs, & Validation', 'Accessing Device Hardware (Camera, Location, Storage)', 'Local Storage & SQLite On-Device Databases']
        },
        {
          title: 'Module 3: State Management & External Services (Weeks 7-9)',
          items: ['Advanced State Management (Provider/Riverpod or Redux/Context)', 'Fetching Remote Data & Integrating REST APIs', 'Firebase Integration (Authentication, Firestore, Push Notifications)', 'Offline First Data Syncing']
        },
        {
          title: 'Module 4: Testing & App Store Publishing (Weeks 10-12)',
          items: ['App Performance Optimization & Debugging', 'Building APKs and iOS Bundle Archives', 'Google Play Console & Apple App Store Guidelines', 'Capstone Project: Deployable Multi-screen Android & iOS App']
        }
      ]
    },
    'Cybersecurity': {
      intro: 'Learn how to protect systems, networks, and applications from real-world threats.',
      modules: [
        {
          title: 'Module 1: Networking & System Administration (Weeks 1-3)',
          items: ['OSI Model, TCP/IP Suite, Protocols, & Subnetting', 'Linux Command Line & System Administration', 'Windows Security & Active Directory Basics', 'Virtualization (VirtualBox/VMware setup for testing)']
        },
        {
          title: 'Module 2: Threat Detection & Ethical Hacking (Weeks 4-6)',
          items: ['Information Gathering & Reconnaissance (Nmap, Wireshark)', 'Vulnerability Scanning & Risk Assessment', 'Network Security, Firewalls, & IDS/IPS Systems', 'Password Cracking & Social Engineering Attack Prevention']
        },
        {
          title: 'Module 3: Web Security & Incident Response (Weeks 7-9)',
          items: ['OWASP Top 10 Vulnerabilities (SQLi, XSS, CSRF)', 'Cryptography Fundamentals (Symmetric/Asymmetric, PKI)', 'Incident Response Pipelines & Forensics Basics', 'Log Analysis & SIEM Tools Introduction']
        },
        {
          title: 'Module 4: Security Auditing & Practical Defense (Weeks 10-12)',
          items: ['Security Policy Frameworks & Compliance', 'Hands-on Penetration Testing Lab Exercises', 'Hardening Systems & Cloud Infrastructure Security', 'Capstone: Security Assessment & Incident Remediation Report']
        }
      ]
    },
    'Data Science with Python': {
      intro: 'Analyze data and build predictive models using Python with real-world datasets.',
      modules: [
        {
          title: 'Module 1: Python Programming & Math (Weeks 1-3)',
          items: ['Python Core, Data Structures, Functions & Modules', 'Jupyter Notebooks & Development Environments', 'Linear Algebra & Essential Calculus Concepts', 'Applied Probability & Descriptive Statistics']
        },
        {
          title: 'Module 2: Data Wrangling & Exploration (Weeks 4-6)',
          items: ['Numerical Computing with NumPy', 'Data Manipulation & Wrangling with Pandas', 'Exploratory Data Analysis (EDA) Techniques', 'Data Visualization with Matplotlib & Seaborn']
        },
        {
          title: 'Module 3: Machine Learning Foundations (Weeks 7-9)',
          items: ['Supervised Learning: Regression & Classification Models', 'Unsupervised Learning: Clustering (K-Means) & PCA', 'Model Evaluation Metrics, Cross-Validation, & Tuning', 'Scikit-Learn Pipelines & Feature Engineering Techniques']
        },
        {
          title: 'Module 4: Advanced Predictive Modeling (Weeks 10-12)',
          items: ['Feature Engineering & Data Preprocessing Strategies', 'Time Series Analysis & Forecasting', 'Model Deployment using Streamlit or Flask', 'Capstone: End-to-End Machine Learning Pipeline with Real-World Dataset']
        }
      ]
    },
    'Data Analytics': {
      intro: 'Gain the practical skills needed to translate data into insights and smarter business decisions.',
      modules: [
        {
          title: 'Module 1: Excel for Advanced Analytics (Weeks 1-3)',
          items: ['Advanced Formulas (XLOOKUP, INDEX/MATCH, Logical Functions)', 'Pivot Tables, Pivot Charts, & Slicers', 'Data Cleaning & Transformation in Excel', 'Building Dynamic Financial & Business Models']
        },
        {
          title: 'Module 2: Database Querying with SQL (Weeks 4-6)',
          items: ['SQL Syntax, SELECT Statements, & Filtering (`WHERE`, `HAVING`)', 'Multi-table Queries with INNER/LEFT/RIGHT JOINs', 'Aggregate Functions & Grouping (`GROUP BY`)', 'Subqueries, CTEs (Common Table Expressions) & Window Functions']
        },
        {
          title: 'Module 3: Business Intelligence with Power BI (Weeks 7-9)',
          items: ['Connecting Data Sources & Power Query ETL', 'Data Modeling & Relationship Building', 'DAX (Data Analysis Expressions) Calculated Columns & Measures', 'Designing Interactive Dashboards & Executive Reports']
        },
        {
          title: 'Module 4: Business Insights & Storytelling (Weeks 10-12)',
          items: ['Key Performance Indicators (KPI) Tracking', 'Data Storytelling & Presentation for Stakeholders', 'Exploratory Business Case Studies', 'Capstone: End-to-End Business Intelligence Report with Actionable Insights']
        }
      ]
    }
  };

  if (registrationModal) {
    registrationModal.addEventListener('show.bs.modal', function (event) {
      const button = event.relatedTarget;
      const courseName = button?.getAttribute('data-course') || 'Course';
      const card = button?.closest('.feature-item');
      const priceText = card?.querySelector('.feature-number')?.textContent.trim() || '₦0';

      const dynamicTitle = registrationModal.querySelector('#dynamicCourseName');
      const visibleCourseInput = registrationModal.querySelector('#inputCourse');
      const hiddenCourseInput = registrationModal.querySelector('#hiddenCourseInput');
      const priceInput = registrationModal.querySelector('#inputCoursePrice');
      const tuitionText = registrationModal.querySelector('#tuitionAmountText');

      if (dynamicTitle) dynamicTitle.textContent = courseName;
      if (visibleCourseInput) visibleCourseInput.value = courseName;
      if (hiddenCourseInput) hiddenCourseInput.value = courseName;
      if (priceInput) priceInput.value = priceText;
      if (tuitionText) tuitionText.textContent = priceText;
    });
  }

  if (curriculumModal) {
    curriculumModal.addEventListener('show.bs.modal', function (event) {
      const button = event.relatedTarget;
      const courseName = button?.getAttribute('data-course') || 'Course';
      const curriculum = courseCurriculum[courseName] || {
        intro: 'Explore the key training modules for this program.',
        modules: [
          {
            title: 'Curriculum Overview',
            items: ['Course curriculum details will be provided soon.']
          }
        ]
      };

      const titleElem = curriculumModal.querySelector('#curriculumCourseName');
      const introElem = curriculumModal.querySelector('#curriculumIntro');
      const accordionElem = curriculumModal.querySelector('#curriculumAccordion');

      if (titleElem) titleElem.textContent = courseName;
      if (introElem) introElem.textContent = curriculum.intro;
      if (accordionElem) {
        accordionElem.innerHTML = '';
        curriculum.modules.forEach((module, index) => {
          const itemId = `curriculumModule${index + 1}`;
          const headerId = `curriculumHeader${index + 1}`;

          const accordionItem = document.createElement('div');
          accordionItem.className = 'accordion-item bg-primary text-white border-0 mb-2 rounded';

          const header = document.createElement('h2');
          header.className = 'accordion-header';
          header.id = headerId;

          const buttonEl = document.createElement('button');
          buttonEl.className = 'accordion-button collapsed bg-secondary text-warning fw-bold';
          buttonEl.type = 'button';
          buttonEl.setAttribute('data-bs-toggle', 'collapse');
          buttonEl.setAttribute('data-bs-target', `#${itemId}`);
          buttonEl.setAttribute('aria-expanded', 'false');
          buttonEl.setAttribute('aria-controls', itemId);
          buttonEl.textContent = module.title;

          header.appendChild(buttonEl);

          const collapse = document.createElement('div');
          collapse.id = itemId;
          collapse.className = 'accordion-collapse collapse';
          collapse.setAttribute('aria-labelledby', headerId);
          collapse.setAttribute('data-bs-parent', '#curriculumAccordion');

          const body = document.createElement('div');
          body.className = 'accordion-body small text-white-50';
          body.innerHTML = module.items.map(item => `• ${item}`).join('<br>');

          collapse.appendChild(body);
          accordionItem.appendChild(header);
          accordionItem.appendChild(collapse);
          accordionElem.appendChild(accordionItem);
        });
      }
    });
  }
});
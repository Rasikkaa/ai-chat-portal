#!/usr/bin/env python
"""
Create comprehensive demo data for AI Chat Portal
"""
import os
import django
from datetime import datetime, timedelta

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'chat_portal.settings')
django.setup()

from conversations.models import Conversation, Message

def create_demo_data():
    print("Creating demo data for AI Chat Portal...")
    
    # Clear existing data
    Conversation.objects.all().delete()
    
    # Demo Conversation 1: Travel Planning
    conv1 = Conversation.objects.create(
        title="Planning Trip to Japan",
        participants=["user"],
        status="ended",
        summary="Discussed travel plans to Japan including best time to visit, must-see places like Tokyo and Kyoto, cultural etiquette, and budget considerations.",
        start_time=datetime.now() - timedelta(days=7),
        end_time=datetime.now() - timedelta(days=7, hours=-1)
    )
    
    messages1 = [
        ("user", "I'm planning a trip to Japan next spring. Can you help me with some recommendations?"),
        ("ai", "I'd be happy to help you plan your trip to Japan! Spring is an excellent time to visit, especially for cherry blossom season (sakura). Here are some key recommendations:\n\n1. **Best Time**: Late March to early May for cherry blossoms\n2. **Must-visit Cities**: Tokyo, Kyoto, Osaka\n3. **Cultural Sites**: Temples, shrines, traditional gardens\n4. **Food**: Try sushi, ramen, tempura, and local specialties\n\nWhat specific aspects would you like to know more about?"),
        ("user", "What's the budget I should expect for a 10-day trip?"),
        ("ai", "For a 10-day Japan trip, here's a rough budget breakdown:\n\n**Budget Option**: $2,000-3,000\n- Hostels/budget hotels: $30-50/night\n- Local food/convenience stores: $30-40/day\n- Local transport passes: $200-300\n\n**Mid-range**: $3,500-5,000\n- Business hotels: $80-120/night\n- Mix of restaurants: $50-70/day\n- JR Pass + local transport: $400-500\n\n**Luxury**: $6,000+\n- High-end hotels: $200+/night\n- Fine dining: $100+/day\n- Private transport options\n\nDon't forget flights ($800-1,500) and activities ($500-1,000)!"),
        ("user", "Thanks! What about cultural etiquette I should know?"),
        ("ai", "Great question! Here are essential Japanese etiquette tips:\n\n**Bowing**: Slight bow when greeting, deeper for thanks\n**Shoes**: Remove shoes when entering homes, some restaurants\n**Chopsticks**: Don't stick them upright in rice, don't pass food chopstick-to-chopstick\n**Public Transport**: Keep quiet, don't eat, offer priority seats\n**Tipping**: Not customary in Japan, can be considered rude\n**Business Cards**: Receive with both hands, treat respectfully\n**Onsen**: Wash thoroughly before entering hot springs\n\nJapanese people are very understanding of foreigners, so don't worry too much!")
    ]
    
    for sender, content in messages1:
        Message.objects.create(
            conversation=conv1,
            sender=sender,
            content=content,
            created_at=conv1.start_time + timedelta(minutes=len(Message.objects.filter(conversation=conv1)) * 5)
        )
    
    # Demo Conversation 2: Work Project Discussion
    conv2 = Conversation.objects.create(
        title="Website Redesign Project Planning",
        participants=["user"],
        status="ended",
        summary="Discussed website redesign project including timeline, technology stack, team requirements, and budget allocation. Decided on React frontend with Node.js backend.",
        start_time=datetime.now() - timedelta(days=3),
        end_time=datetime.now() - timedelta(days=3, hours=-2)
    )
    
    messages2 = [
        ("user", "I need to plan a website redesign project for our company. Where should I start?"),
        ("ai", "Great project! Let's break down the website redesign planning:\n\n**1. Discovery Phase**\n- Analyze current site performance\n- User research and feedback\n- Competitor analysis\n- Define goals and KPIs\n\n**2. Planning Phase**\n- Create site map and user flows\n- Wireframing and prototyping\n- Technology stack selection\n- Timeline and resource planning\n\n**3. Design & Development**\n- UI/UX design\n- Frontend development\n- Backend integration\n- Testing and optimization\n\nWhat's your current website's main issues?"),
        ("user", "The site is slow, not mobile-friendly, and the design looks outdated. We get about 10,000 visitors monthly."),
        ("ai", "Perfect context! For a site with 10K monthly visitors, here's my recommendation:\n\n**Technology Stack**:\n- Frontend: React or Vue.js for modern UI\n- Backend: Node.js or Python Django\n- Database: PostgreSQL or MongoDB\n- Hosting: AWS, Vercel, or Netlify\n\n**Timeline (3-4 months)**:\n- Week 1-2: Discovery and planning\n- Week 3-6: Design and wireframes\n- Week 7-12: Development\n- Week 13-16: Testing and launch\n\n**Team Needed**:\n- 1 Project Manager\n- 1 UI/UX Designer\n- 2 Developers (Frontend + Backend)\n- 1 QA Tester\n\nBudget estimate: $25,000-50,000 depending on complexity."),
        ("user", "That sounds reasonable. What about SEO considerations during the redesign?"),
        ("ai", "Excellent question! SEO is crucial during redesigns:\n\n**Pre-Launch SEO**:\n- Audit current site's top-performing pages\n- Map old URLs to new ones (301 redirects)\n- Optimize page load speeds\n- Ensure mobile responsiveness\n- Maintain or improve content quality\n\n**Technical SEO**:\n- Clean URL structure\n- Proper heading hierarchy (H1, H2, H3)\n- Meta titles and descriptions\n- Schema markup\n- XML sitemap\n- Google Analytics and Search Console setup\n\n**Content Strategy**:\n- Keep high-performing content\n- Improve thin or duplicate content\n- Add new valuable content\n- Optimize images with alt text\n\nPlan for a temporary traffic dip (10-20%) for 2-4 weeks post-launch, then expect improvements!")
    ]
    
    for sender, content in messages2:
        Message.objects.create(
            conversation=conv2,
            sender=sender,
            content=content,
            created_at=conv2.start_time + timedelta(minutes=len(Message.objects.filter(conversation=conv2)) * 8)
        )
    
    # Demo Conversation 3: Learning Programming
    conv3 = Conversation.objects.create(
        title="Learning Python Programming",
        participants=["user"],
        status="ended",
        summary="Beginner's guide to learning Python programming, including resources, practice projects, and career advice for software development.",
        start_time=datetime.now() - timedelta(days=1),
        end_time=datetime.now() - timedelta(days=1, hours=-1)
    )
    
    messages3 = [
        ("user", "I want to learn Python programming from scratch. What's the best approach?"),
        ("ai", "Excellent choice! Python is perfect for beginners. Here's a structured learning path:\n\n**Phase 1: Basics (2-4 weeks)**\n- Variables, data types, operators\n- Control structures (if/else, loops)\n- Functions and modules\n- Basic input/output\n\n**Phase 2: Intermediate (4-6 weeks)**\n- Object-oriented programming\n- File handling\n- Error handling (try/except)\n- Libraries (requests, json, datetime)\n\n**Phase 3: Projects (ongoing)**\n- Build small projects\n- Web scraping\n- Data analysis\n- Web development with Django/Flask\n\n**Resources**:\n- Python.org tutorial (free)\n- Automate the Boring Stuff (free book)\n- Codecademy or freeCodeCamp\n- Practice on HackerRank or LeetCode"),
        ("user", "What kind of projects should I build as a beginner?"),
        ("ai", "Great question! Here are beginner-friendly Python projects:\n\n**Beginner Projects**:\n1. **Calculator** - Basic math operations\n2. **To-Do List** - Add, remove, mark tasks\n3. **Number Guessing Game** - Random number generation\n4. **Password Generator** - Random secure passwords\n5. **Weather App** - Use weather API\n\n**Intermediate Projects**:\n1. **Web Scraper** - Extract data from websites\n2. **Personal Finance Tracker** - Track expenses\n3. **Quiz Application** - Multiple choice questions\n4. **File Organizer** - Sort files by type\n5. **Simple Web Blog** - Using Flask/Django\n\n**Advanced Projects**:\n1. **Chat Application** - Real-time messaging\n2. **Data Visualization Dashboard** - Charts and graphs\n3. **Machine Learning Model** - Predict something\n\nStart simple and gradually increase complexity!"),
        ("user", "How long does it typically take to become job-ready in Python?"),
        ("ai", "Timeline varies by person and dedication, but here's a realistic breakdown:\n\n**3-6 Months (Full-time study)**:\n- 6-8 hours daily learning\n- Complete 5-10 projects\n- Learn web framework (Django/Flask)\n- Basic database knowledge\n- Version control (Git)\n\n**6-12 Months (Part-time)**:\n- 2-3 hours daily\n- Weekend project work\n- Online courses + practice\n- Build portfolio website\n\n**Job-Ready Skills Checklist**:\n✅ Core Python concepts\n✅ Web framework (Django/Flask)\n✅ Database basics (SQL)\n✅ Git version control\n✅ 3-5 portfolio projects\n✅ Basic testing knowledge\n✅ API development\n✅ Problem-solving skills\n\n**Career Paths**:\n- Web Developer ($60K-100K+)\n- Data Analyst ($55K-85K+)\n- DevOps Engineer ($70K-120K+)\n- Machine Learning Engineer ($90K-150K+)\n\nConsistency is key - even 1 hour daily makes a difference!")
    ]
    
    for sender, content in messages3:
        Message.objects.create(
            conversation=conv3,
            sender=sender,
            content=content,
            created_at=conv3.start_time + timedelta(minutes=len(Message.objects.filter(conversation=conv3)) * 6)
        )
    
    # Demo Conversation 4: Active conversation
    conv4 = Conversation.objects.create(
        title="Healthy Cooking Tips",
        participants=["user"],
        status="active",
        start_time=datetime.now() - timedelta(hours=2)
    )
    
    messages4 = [
        ("user", "I want to start cooking healthier meals at home. Any tips for a beginner?"),
        ("ai", "Fantastic goal! Healthy home cooking is rewarding and saves money. Here are beginner-friendly tips:\n\n**Start Simple**:\n- Master 5-7 basic recipes first\n- Focus on whole foods: vegetables, lean proteins, whole grains\n- Batch cook on weekends\n\n**Essential Techniques**:\n- Roasting vegetables (olive oil, salt, pepper, 400°F)\n- Grilling or baking proteins\n- Steaming instead of frying\n- Using herbs and spices for flavor\n\n**Meal Prep Ideas**:\n- Cook grains in bulk (quinoa, brown rice)\n- Pre-cut vegetables\n- Marinate proteins overnight\n- Make large batches of soups/stews\n\nWhat type of cuisine interests you most?"),
        ("user", "I love Mediterranean food. Is it healthy?"),
        ("ai", "Mediterranean cuisine is one of the healthiest! It's rich in:\n\n**Key Components**:\n- **Olive oil** - Healthy fats, anti-inflammatory\n- **Fish** - Omega-3 fatty acids\n- **Vegetables** - Antioxidants, fiber\n- **Whole grains** - Sustained energy\n- **Legumes** - Plant protein, fiber\n- **Nuts** - Healthy fats, protein\n\n**Easy Mediterranean Meals**:\n1. **Greek Salad** - Tomatoes, cucumber, olives, feta\n2. **Grilled Fish** - With lemon and herbs\n3. **Hummus & Vegetables** - Great snack\n4. **Quinoa Tabbouleh** - Fresh herbs, tomatoes\n5. **Ratatouille** - Mixed roasted vegetables\n\n**Shopping List Staples**:\n- Extra virgin olive oil\n- Lemons, garlic, fresh herbs\n- Canned tomatoes, olives\n- Chickpeas, lentils\n- Greek yogurt, feta cheese\n\nWould you like specific recipes for any of these?")
    ]
    
    for sender, content in messages4:
        Message.objects.create(
            conversation=conv4,
            sender=sender,
            content=content,
            created_at=conv4.start_time + timedelta(minutes=len(Message.objects.filter(conversation=conv4)) * 10)
        )
    
    print(f"[OK] Created {Conversation.objects.count()} demo conversations")
    print(f"[OK] Created {Message.objects.count()} demo messages")
    
    # Print summary
    print("\n[SUMMARY] Demo Data Summary:")
    for conv in Conversation.objects.all():
        print(f"- {conv.title} ({conv.status}) - {conv.messages.count()} messages")

if __name__ == "__main__":
    create_demo_data()
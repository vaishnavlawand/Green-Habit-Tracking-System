# 🌱 EcoTracker - Enhanced Green Habit Tracking System

A comprehensive web application for tracking green habits and promoting environmental sustainability with advanced admin features.

## ✨ New Enhanced Features

### 🔧 **FIXED ISSUES:**
- ✅ **Admin Dashboard Routing** - Fixed redirect issue, admin now goes to proper admin dashboard
- ✅ **Habit Management** - Complete CRUD operations for habits (Create, Read, Update, Delete)
- ✅ **Badge Management** - Full badge system with admin controls
- ✅ **Report Generation** - Comprehensive analytics and data export
- ✅ **Profile Page Error** - Fixed all profile-related errors
- ✅ **Enhanced UI** - Improved responsiveness and user experience

### 🆕 **NEW ADMIN FEATURES:**
- **📊 Advanced Analytics Dashboard** with real-time statistics
- **👥 User Management** - View, edit, delete users with search functionality
- **📋 Complete Habit Management** - Add, edit, deactivate habits with modal interfaces
- **🏆 Badge Management System** - Create custom badges with icons, colors, and thresholds
- **📈 Detailed Reports** - Monthly stats, category performance, activity logs
- **📥 Data Export** - Export all system data in JSON format
- **🔍 Search & Filter** - Advanced filtering across all admin panels

### 🎯 **ENHANCED USER FEATURES:**
- **📱 Responsive Design** - Works perfectly on mobile devices
- **⚡ Real-time Updates** - Instant feedback on habit completion
- **🎨 Improved UI/UX** - Modern, clean interface with animations
- **📊 Better Charts** - Interactive progress visualization
- **🎯 Custom Habits** - Users can create personalized habits
- **🏆 Enhanced Leaderboard** - Podium display and detailed rankings
- **📝 Activity Feed** - See recent habit completions
- **🎖️ Badge Progress Tracking** - Visual progress bars to next badge

## 🚀 Quick Start

### **Prerequisites**
- Python 3.7+ installed
- pip package manager

### **Installation Steps**

1. **Extract the zip file**
   ```bash
   unzip green_habit_tracker_enhanced.zip
   cd green_habit_tracker_enhanced
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Access the application**
   - Open browser to: `http://localhost:5000`
   - **Admin Login**: username=`admin`, password=`admin123`
   - **User Registration**: Create new accounts via registration page

## 👨‍💼 Admin Features

### **Dashboard Overview**
- 📊 System statistics (users, habits, completions, badges)
- 👥 Recent user registrations
- 🏆 Top performing users
- 📋 Most popular habits
- 📈 Quick action buttons

### **User Management**
- View all registered users
- Search users by name/email
- Delete user accounts
- View user statistics and progress
- User activity monitoring

### **Habit Management**
- ➕ Add new habits with custom points and categories
- ✏️ Edit existing habits (name, description, points, category)
- 🚫 Deactivate habits (soft delete)
- 📊 View habit completion statistics
- 🔍 Filter habits by category
- 📱 Modal-based editing interface

### **Badge Management** (NEW!)
- 🎨 Create custom badges with icons and colors
- ⚙️ Set point thresholds for badge earning
- ✏️ Edit badge properties
- 🚫 Deactivate badges
- 📊 Track how many users earned each badge
- 🎯 Visual badge preview system

### **Reports & Analytics** (NEW!)
- 📊 Monthly performance statistics
- 📋 Category-wise habit analysis
- 📝 Recent activity logs (50 most recent)
- 💾 Data export functionality
- 📈 System health metrics
- 🧠 AI-powered insights
- 📅 Time-based trend analysis

## 👤 User Features

### **Enhanced Dashboard**
- 📊 Interactive progress charts
- ⭐ Points, completed habits, streaks, badges
- 📝 Recent activity feed
- ⚡ Quick action buttons
- 🏆 Badge collection display

### **Smart Habit Tracking**
- 📋 Browse habits by category
- 🔍 Filter habits with tabs
- ✅ One-click habit completion
- 🎯 Daily habit refresh
- ➕ Add personal custom habits
- 📱 Mobile-optimized interface

### **Competitive Elements**
- 🏆 Leaderboard with podium display
- 📊 Real-time ranking
- 🎖️ Badge progression system
- 🔥 Streak tracking
- 💪 Motivation quotes and tips

### **Profile & Progress**
- 👤 Complete profile overview
- 🏆 Achievement showcase
- 📈 Progress visualization
- 🎯 Next badge progress
- 💡 Personalized improvement tips

## 🎨 Technical Enhancements

### **Backend Improvements**
- 🔒 Proper admin authentication
- 📊 Enhanced database queries
- 🚀 Optimized routing
- 🛡️ Better error handling
- 📝 Comprehensive logging

### **Frontend Enhancements**
- 🎨 Modern CSS with CSS Grid/Flexbox
- ⚡ JavaScript ES6+ features
- 📊 Chart.js integration
- 📱 Responsive design system
- 🎭 Smooth animations and transitions
- 🔍 Search functionality
- 📋 Form validation
- 🎯 Interactive modals

### **Database Schema**
- 👥 Users table with admin flags
- 📋 Habits with categories and status
- 🏆 Flexible badge system
- 📊 Detailed progress tracking
- 📝 Activity logging
- 🎯 Custom habit support

## 🏗️ Project Structure

```
green_habit_tracker_enhanced/
├── app.py                     # Main Flask application
├── requirements.txt           # Dependencies
├── README.md                 # Documentation
├── habit_tracker.db          # SQLite database (auto-created)
├── templates/                # HTML templates
│   ├── base.html            # Base template with navigation
│   ├── index.html           # Landing page
│   ├── login.html           # Login page
│   ├── register.html        # Registration page
│   ├── dashboard.html       # User dashboard
│   ├── habits.html          # Habits tracking page
│   ├── leaderboard.html     # Leaderboard page
│   ├── profile.html         # User profile page
│   ├── about.html           # About page
│   ├── tutorial.html        # Tutorial page
│   ├── admin_dashboard.html # Admin dashboard
│   ├── admin_users.html     # User management
│   ├── admin_habits.html    # Habit management
│   ├── admin_badges.html    # Badge management
│   └── admin_reports.html   # Reports & analytics
└── static/                  # Static assets
    ├── css/
    │   └── style.css       # Enhanced stylesheet
    └── js/
        └── app.js          # Enhanced JavaScript
```

## 🎯 Habit Categories & Points

| Category | Point Range | Examples |
|----------|-------------|----------|
| ⚡ Energy Conservation | 8-20 pts | Turn off lights, unplug devices |
| ♻️ Waste Reduction | 10-25 pts | Reusable items, recycling |
| 🚲 Sustainable Transportation | 20-30 pts | Walk, bike, public transport |
| 💧 Water Conservation | 10-15 pts | Shorter showers, fix leaks |
| 🌿 Green Living | 15-25 pts | Plant-based meals, eco products |

## 🏆 Badge System

| Badge | Threshold | Icon | Description |
|-------|-----------|------|-------------|
| 🌱 Beginner | 0+ points | 🌱 | Start your eco journey |
| ⚔️ Eco Warrior | 100+ points | ⚔️ | Committed to green habits |
| 🏆 Green Champion | 500+ points | 🏆 | Leading by example |
| 👑 Environmental Leader | 1000+ points | 👑 | Making a real difference |

## 🔧 Troubleshooting

### **Common Issues:**

1. **Module not found error**
   ```bash
   pip install Flask==2.3.2 Werkzeug==2.3.6
   ```

2. **Database error**
   - Delete `habit_tracker.db` file
   - Restart the application

3. **Port in use**
   - Change port in `app.py`: `app.run(debug=True, port=5001)`

4. **Admin login issues**
   - Username: `admin`
   - Password: `admin123`
   - Case sensitive!

### **Performance Tips:**
- Clear browser cache if styling issues occur
- Use Chrome/Firefox for best experience
- Enable JavaScript for full functionality

## 🔐 Security Features

- 🔒 Password hashing with Werkzeug
- 🛡️ Session management
- 🚫 SQL injection protection
- 👮‍♀️ Admin role verification
- 🔐 CSRF protection ready

## 🎉 What's New in This Version

### **v2.0 - Enhanced Edition**
- ✅ **Fixed Admin Dashboard** - Proper routing and navigation
- 🆕 **Complete Admin Panel** - Full CRUD operations
- 🎨 **Modern UI/UX** - Responsive design with animations
- 📊 **Advanced Analytics** - Detailed reports and insights
- 🏆 **Badge Management** - Create and manage custom badges
- 🔍 **Search & Filter** - Enhanced data discovery
- 📱 **Mobile Optimization** - Works on all devices
- ⚡ **Real-time Updates** - Instant feedback system
- 🎯 **Custom Habits** - User-generated content
- 📈 **Better Charts** - Interactive visualizations

## 🚀 Future Enhancements

- 🔔 Push notifications
- 📱 Mobile app version
- 🤝 Social features
- 📊 Advanced analytics
- 🎮 Gamification elements
- 🌍 Multi-language support
- ☁️ Cloud deployment
- 📧 Email notifications

## 📄 License

This project is created for educational purposes. Feel free to modify and use as needed.

## 🤝 Contributing

1. Fork the repository
2. Create feature branch
3. Make changes
4. Test thoroughly
5. Submit pull request

## 💬 Support

For issues or questions:
1. Check troubleshooting section
2. Review code comments
3. Test with fresh database
4. Verify all dependencies

---

**🌱 Happy Green Living! Make every habit count! 🌍**

*Built with ❤️ for a sustainable future*

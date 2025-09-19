# My Hub - Progressive Web App

## Project Overview
My Hub is a personal organization Progressive Web App (PWA) that helps users track anime, manage projects, organize bookmarks, and store secure vault data. The application is built with vanilla HTML, CSS, and JavaScript, and uses Firebase for backend services including authentication and data synchronization.

## Recent Changes
- **2025-09-19**: Imported GitHub project and configured for Replit environment
- **2025-09-19**: Set up Python HTTP server to serve static files on port 5000
- **2025-09-19**: Configured workflow and deployment settings for production
- **2025-09-19**: Verified PWA functionality and Firebase integration
- **2025-09-19**: Updated incomplete pages (vault, profile, insights) with modern app shell layout
- **2025-09-19**: Integrated comprehensive CSS styling for all page components
- **2025-09-19**: Enhanced insights page with detailed analytics and statistics
- **2025-09-19**: Completed styling consistency across all pages in the PWA

## User Preferences
- Keep the project simple and maintain vanilla JavaScript approach
- Use Firebase for all backend services (no local backend needed)
- Maintain PWA features for offline functionality

## Project Architecture

### Frontend Structure
- **Technology**: Pure HTML5, CSS3, and vanilla JavaScript
- **PWA Features**: Service worker, manifest.json, offline support
- **Framework**: No framework - vanilla web technologies
- **Build System**: None required - serves static files directly

### Key Files
- `index.html` - Main landing page with authentication modal
- `anime.html` - Anime tracking interface
- `projects.html` - Project management interface  
- `bookmarks.html` - Bookmark organization tool
- `vault.html` - Secure data storage (password protected)
- `profile.html` - User profile and settings
- `manifest.json` - PWA manifest for app installation
- `sw.js` - Service worker for offline functionality
- `firebase.json` - Firebase hosting configuration
- `server.py` - Python HTTP server for development

### Core Features
1. **Anime Tracker**: Track watching, completed, and upcoming anime
2. **Projects Vault**: Manage ongoing and future projects
3. **Bookmarks Manager**: Organize tools and entertainment links
4. **Secure Vault**: Password-protected storage for sensitive data
5. **PWA Support**: Offline functionality and app installation
6. **Firebase Integration**: User authentication and cloud data sync

### Dependencies
- **Frontend**: Pure vanilla JavaScript (no npm dependencies)
- **Backend**: Firebase services (hosted)
- **Development Server**: Python 3.11 HTTP server
- **Authentication**: Firebase Auth with email verification
- **Database**: Firebase Firestore for data storage

### Development Setup
1. Server runs on port 5000 with custom headers for PWA support
2. Static files served with proper cache control headers
3. CORS enabled for Replit proxy compatibility
4. Service worker provides offline functionality

### Deployment Configuration
- **Type**: Autoscale (static website)
- **Command**: `python server.py`
- **Port**: 5000
- **Environment**: Production-ready with proper headers

### Firebase Configuration
The project includes pre-configured Firebase settings for:
- Authentication (email/password)
- Firestore database
- Hosting configuration
- Security rules for user data isolation

### Security Features
- Email verification required for cloud sync
- Password-protected vault for sensitive data
- User data isolation through Firestore security rules
- HTTPS enforced in production

## Current Status
✅ **Fully Functional**: The application is ready for use with all core features working
✅ **PWA Ready**: Service worker registered and manifest configured
✅ **Firebase Connected**: Authentication and data sync operational
✅ **Development Server**: Running on port 5000 with proper configuration
✅ **Deployment Ready**: Production configuration set up

## Notes
- No build process required - serves static files directly
- Firebase handles all backend functionality
- PWA icons can be generated using the included `create-icons.html` tool
- All user data syncs to Firebase when authenticated and email verified
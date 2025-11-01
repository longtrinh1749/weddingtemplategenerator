# Wedding Templates

## Overview

An online platform that allows couples to create personalized wedding invitation websites with custom URL paths (e.g., `mywebsite.com/long-and-phuong-wedding`). Guests can RSVP, view wedding details, see photos, and interact with the wedding event through a beautiful, customizable digital invitation.

## Features

### Subscription Tiers

#### Free Tier
- Access to default/pre-built templates (limited selection)
- Basic template customization (fill wedding information, upload images)
- Standard URL paths (e.g., `mywebsite.com/long-and-phuong-wedding`)
- Basic RSVP system
- Guest list management (up to 50 guests)
- Photo gallery (limited storage)
- Basic analytics
- Wedding preparation checklist

#### Premium Tier
- **Drag-and-drop template builder** - Full customization control
- Access to all premium templates
- Advanced template customization (layouts, sections, design elements)
- Custom logo and branding options
- Section reordering and visibility toggles
- Unlimited guest list management
- Unlimited photo storage
- Custom domain support
- Advanced analytics and insights
- SMS notifications
- Priority support
- Advanced wedding preparation features

### Core Features

#### 1. Custom URL Path Websites
- Each couple gets a unique URL path (e.g., `mywebsite.com/long-and-phuong-wedding`)
- Easy-to-remember, personalized URLs
- SEO-friendly slug generation
- URL customization with name validation
- Duplicate URL prevention
- **Premium**: Custom domain support (e.g., `longandphuong.com`)

#### 2. Template Library & Website Builder

**Free Tier:**
- Access to default/pre-built templates (limited selection)
- Simple form-based customization
- Fill in wedding information (date, venue, couple story, etc.)
- Upload photos and images
- Basic color scheme selection
- Preview before publishing

**Premium Tier:**
- **Drag-and-drop editor** for advanced customization
- Real-time preview of changes
- Full access to premium template library
- Custom logo and branding options
- Section reordering and visibility toggles
- Advanced layout customization
- Video embedding capabilities
- Custom CSS/HTML editing
- Multiple template switching
- Template elements library (widgets, components)

#### 4. Wedding Information Management
- Couple's story and "How We Met" section
- Wedding date, time, and location
- Venue details with embedded maps (Google Maps integration)
- Dress code and special instructions
- Schedule of events (ceremony, reception, rehearsal dinner, etc.)
- Accommodation recommendations
- Transportation and parking information
- Weather backup plans

#### 5. RSVP System
- Digital RSVP form with guest confirmation
- Guest list management (add, edit, remove guests)
- Multiple event RSVP (ceremony, reception, rehearsal dinner)
- Plus-one management
- Dietary restrictions and special requests
- RSVP deadline reminders
- Automatic confirmation emails
- RSVP status tracking (confirmed, pending, declined)

#### 6. Guest Management
- **Free**: Up to 50 guests
- **Premium**: Unlimited guests
- Guest list import/export (CSV, Excel) - **Premium**
- Guest categories (family, friends, colleagues, etc.)
- Table assignment planning
- Attendance tracking and analytics
- Guest messaging and communication tools
- Search and filter guest lists
- Bulk actions on guests

#### 7. Photo & Media Gallery
- **Free**: Limited photo uploads (up to 20 photos)
- **Premium**: Unlimited photo uploads
- Photo albums and collections
- Engagement photos display
- Photo sharing and download options
- Guest photo submission feature
- Photo moderation tools
- Social media integration (Instagram, Facebook)

#### 8. Countdown Timer
- Real-time countdown to wedding date
- Customizable countdown design
- Display on homepage or dedicated section
- Multiple date support (ceremony, reception)

#### 9. Gift Registry Integration
- Links to multiple gift registries (Amazon, Target, etc.)
- Custom gift registry page
- Cash fund options (honeymoon fund, charity donations)
- Gift tracking and thank-you management
- Wishlist creation

#### 10. Guest Interaction Features
- Guest message/wishes wall
- Photo sharing by guests (with moderation)
- Memory sharing section
- Guest book functionality
- Social media feed integration
- Hashtag tracking for social media posts

#### 11. Privacy & Security
- Password protection for private events
- Guest access control (invite-only or public)
- Privacy settings customization
- GDPR-compliant data handling
- Secure guest information storage
- Data export and deletion options

#### 12. Analytics & Insights
- **Free**: Basic visitor tracking and RSVP counts
- **Premium**: Advanced analytics
  - Visitor tracking and analytics
  - RSVP response rates
  - Page view statistics
  - Guest engagement metrics
  - Exportable reports (CSV, PDF)
  - Dashboard with key metrics
  - Geographic visitor data

#### 13. Communication Tools
- Email notifications for RSVPs
- Automated reminders (RSVP deadline, wedding date approaching)
- Custom email templates
- SMS notifications (optional, premium feature)
- In-platform messaging
- Email invitation sending

#### 14. Mobile Responsive Design
- Fully responsive layouts for all devices
- Mobile-optimized RSVP forms
- Touch-friendly navigation
- Fast loading times on mobile networks
- Progressive Web App (PWA) support

#### 15. Multilingual Support
- Multiple language options
- Translation management
- Localized date and time formats
- Currency conversion for gift registries
- RTL (Right-to-Left) language support

#### 16. Calendar Integration
- Add to calendar functionality (Google, Outlook, Apple, Outlook.com)
- ICS file download
- Multiple event dates support
- Timezone handling

#### 17. Social Media Integration
- Share wedding website on social platforms
- Social media login for guests (optional)
- Instagram feed integration
- Share buttons for easy sharing
- Open Graph meta tags for beautiful social previews

#### 18. Live Updates
- Real-time RSVP updates
- Live guest count display
- Dynamic content updates
- Notification system
- Real-time collaboration (if multiple admins)

### Additional Features

#### Admin Dashboard
- Centralized management panel
- Template customization tools
- Guest list management
- RSVP tracking and reports
- Settings and configuration
- Activity log and audit trail

#### Payment & Subscriptions
- **Free Tier**: Basic features with limitations
- **Premium Tier**: Full access to all features including drag-and-drop builder
- Payment gateway integration (Stripe, PayPal)
- Subscription management
- Feature unlocking based on plan
- Monthly and annual subscription options
- Free trial period for premium features

#### API & Integrations
- RESTful API for third-party integrations
- Webhook support for events (new RSVP, guest update)
- Calendar service integrations
- Payment gateway integrations
- Email service integrations (SendGrid, Mailgun)

#### 19. Wedding Preparation Tools
- **Free**: Basic checklist
- **Premium**: Advanced preparation features
  - Comprehensive wedding planning checklist
  - Timeline and milestone tracking
  - Budget tracker and expense management
  - Vendor management (photographer, caterer, florist, etc.)
  - Vendor contact information storage
  - Vendor booking status tracking
  - Payment schedule for vendors
  - Task assignment to wedding party members
  - Timeline visualization (months/weeks/days before wedding)
  - Deadline reminders and notifications
  - Document storage (contracts, receipts, etc.)
  - Seating chart planner
  - Menu planning and tasting notes
  - Music playlist planning
  - Day-of timeline creation
  - Emergency contacts list
  - Wedding party contact management
  - Rehearsal dinner planning
  - Post-wedding tasks (thank you cards, name changes, etc.)

#### Custom Domain Support (Premium)
- Connect custom domain (e.g., `longandphuong.com`)
- SSL certificate management
- DNS configuration assistance
- Domain verification

### Future Enhancements
- Video invitation creation
- Virtual wedding events support
- Mobile app (iOS/Android)
- AI-powered template suggestions based on preferences
- Advanced analytics dashboard
- Live streaming integration
- Chat functionality for guests
- Vendor directory and recommendations
- QR code generation for easy access
- Printable PDF invitations
- Song request system for DJ/band
- Polls and surveys for guests (food preferences, activities)

## Project Structure

```
weddingtemplates/
├── README.md
├── backend/          # API and server-side logic
│   ├── api/          # API routes and controllers
│   ├── models/       # Database models
│   ├── services/     # Business logic services
│   ├── middleware/   # Authentication, validation, etc.
│   └── utils/        # Helper functions
├── frontend/         # User interface and website builder
│   ├── admin/        # Admin dashboard
│   ├── builder/      # Website builder interface (Premium)
│   ├── editor/       # Simple form editor (Free tier)
│   ├── public/       # Public wedding invitation pages
│   ├── preparation/  # Wedding preparation tools
│   └── components/   # Reusable UI components
├── templates/        # Wedding invitation templates
│   ├── rustic/
│   ├── modern/
│   ├── classic/
│   └── ...
├── assets/           # Images, fonts, and static resources
├── docs/             # Documentation and API references
└── tests/            # Unit and integration tests
```

## Technology Stack

### Backend
- **Framework**: Node.js (Express) / Python (Django/Flask) / PHP (Laravel)
- **Database**: PostgreSQL / MySQL / MongoDB
- **Cache**: Redis
- **File Storage**: AWS S3 / Cloudinary / Local storage
- **Email Service**: SendGrid / Mailgun / AWS SES

### Frontend
- **Framework**: React / Vue.js / Next.js
- **Styling**: Tailwind CSS / Styled Components
- **State Management**: Redux / Zustand / Context API
- **Form Handling**: React Hook Form / Formik

### Infrastructure
- **Hosting**: AWS / Vercel / Heroku / DigitalOcean
- **CDN**: Cloudflare / AWS CloudFront
- **Monitoring**: Sentry / LogRocket
- **Analytics**: Google Analytics / Plausible

## Installation

```bash
# Clone the repository
git clone [repository-url]

# Install dependencies
cd weddingtemplates

# Backend
cd backend
npm install  # or pip install -r requirements.txt

# Frontend
cd ../frontend
npm install

# Set up environment variables
cp .env.example .env
# Configure database, API keys, and domain settings

# Run database migrations
npm run migrate  # or python manage.py migrate

# Start development servers
# Backend
npm run dev  # or python manage.py runserver

# Frontend (in separate terminal)
cd frontend
npm run dev
```

## Usage

### For Couples (Website Creators)

#### Free Tier Workflow:
1. **Sign Up**: Create a free account on the platform
2. **Create Wedding Website**: Click "Create New Website"
3. **Choose Template**: Select from available free templates
4. **Set URL**: Choose your unique URL path (e.g., `long-and-phuong-wedding`)
5. **Fill Information**: Complete the simple form to customize your template
   - Add your story and couple information
   - Set wedding date, time, and location
   - Upload photos (up to 20)
   - Configure RSVP settings
   - Select from preset color schemes
6. **Add Guests**: Manually add guests (up to 50)
7. **Publish**: Make your website live
8. **Share**: Send your custom URL to wedding guests
9. **Manage**: Track RSVPs and manage guest list through the dashboard
10. **Planning**: Access basic wedding preparation checklist

#### Premium Tier Workflow:
1. **Sign Up & Upgrade**: Create an account and subscribe to premium
2. **Create Wedding Website**: Click "Create New Website"
3. **Choose Template**: Select from all available templates (including premium)
4. **Set URL**: Choose your unique URL path or connect custom domain
5. **Customize with Drag-and-Drop Builder**: 
   - Drag and drop sections to create custom layouts
   - Reorder and show/hide sections
   - Upload unlimited photos
   - Add custom logo and branding
   - Embed videos
   - Customize colors, fonts, and styling
   - Real-time preview of changes
6. **Add Guests**: Import or manually add unlimited guests
7. **Use Planning Tools**: 
   - Access comprehensive wedding preparation checklist
   - Track budget and expenses
   - Manage vendors and bookings
   - Create seating charts
   - Plan timelines and tasks
8. **Publish**: Make your website live
9. **Share**: Send your custom URL or domain to wedding guests
10. **Manage & Analyze**: Track RSVPs, view advanced analytics, and manage guest list

### For Guests

1. **Visit Website**: Access the personalized wedding invitation URL
   - Example: `mywebsite.com/long-and-phuong-wedding`
2. **View Details**: Browse wedding information, photos, and event schedule
3. **RSVP**: Submit your response with dietary preferences and special requests
4. **Interact**: Leave messages, share photos, and engage with the wedding community
5. **Add to Calendar**: Download or sync event dates to your calendar

## API Endpoints

### Wedding Websites
- `POST /api/weddings` - Create new wedding website
- `GET /api/weddings/:id` - Get wedding website details
- `PUT /api/weddings/:id` - Update wedding website
- `DELETE /api/weddings/:id` - Delete wedding website
- `GET /api/weddings/:slug` - Get public wedding website by slug

### RSVP
- `POST /api/weddings/:id/rsvp` - Submit RSVP
- `GET /api/weddings/:id/rsvps` - Get all RSVPs (admin)
- `PUT /api/rsvps/:id` - Update RSVP
- `DELETE /api/rsvps/:id` - Cancel RSVP

### Guests
- `GET /api/weddings/:id/guests` - Get guest list
- `POST /api/weddings/:id/guests` - Add guest
- `PUT /api/guests/:id` - Update guest
- `DELETE /api/guests/:id` - Remove guest
- `POST /api/guests/import` - Import guests from CSV/Excel (Premium)

### Templates
- `GET /api/templates` - Get available templates (filtered by tier)
- `GET /api/templates/:id` - Get template details
- `POST /api/weddings/:id/customize` - Save custom template layout (Premium - drag-and-drop)

### Wedding Preparation
- `GET /api/weddings/:id/preparation/checklist` - Get preparation checklist
- `PUT /api/weddings/:id/preparation/checklist` - Update checklist items
- `GET /api/weddings/:id/preparation/timeline` - Get planning timeline
- `GET /api/weddings/:id/preparation/budget` - Get budget tracker
- `POST /api/weddings/:id/preparation/vendors` - Add vendor
- `GET /api/weddings/:id/preparation/vendors` - Get vendors list
- `PUT /api/preparation/vendors/:id` - Update vendor
- `DELETE /api/preparation/vendors/:id` - Remove vendor
- `POST /api/weddings/:id/preparation/tasks` - Create planning task
- `GET /api/weddings/:id/preparation/tasks` - Get all tasks

## Configuration

Key configuration settings include:
- Domain name and URL routing
- Email service credentials
- Database connection settings
- Payment gateway integration
- Storage configuration for media files
- File upload limits
- Rate limiting settings

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License


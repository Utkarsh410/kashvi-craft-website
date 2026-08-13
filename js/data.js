/* =========================================================================
   KASHVI CRAFT — SITE DATA
   -------------------------------------------------------------------------
   This is the ONLY file you should need to edit to keep the website
   up to date: business info, product photos, prices, gallery images and
   customer reviews all live here as plain JavaScript objects.

   HOW TO UPDATE PRODUCT PHOTOS
   1. Drop your photo into  images/products/  (e.g. images/products/card-01.jpg)
   2. Set the "image" field of the matching product below to that path.
   If a photo is missing, the site automatically shows a nice placeholder
   instead of a broken image — nothing breaks if you leave it empty.

   HOW TO UPDATE PRICES
   Just change the "price" number (in rupees, no commas, no ₹ symbol).
   Set "priceOnRequest: true" instead of a price for fully custom items.

   HOW TO ADD A NEW PRODUCT
   Copy any existing product block, paste it into the PRODUCTS array,
   give it a new unique "id", and fill in the details.
   ========================================================================= */


/* ---------------------------- BUSINESS INFO ---------------------------- */
const SITE_CONFIG = {
  businessName: "Kashvi Craft",
  shortTagline: "DIY | Gift Bazaar",
  scriptTagline: "Handmade with Love",
  description: "Creative Everyday | DIY Ideas — handmade greeting cards, bouquets, photo gifts and personalised presents, crafted by hand in Delhi.",

  location: "Delhi, India",
  email: "hello@kashvicraft.com",

  /* IMPORTANT: replace with the real WhatsApp number, country code first, no + or spaces. */
  whatsappNumber: "919999999999",

  social: {
    instagram: "https://instagram.com/kashvi_craft",
    youtube: "https://youtube.com/@kashvicraft",
    facebook: "https://facebook.com/kashvicraft",
    threads: "https://threads.net/@kashvi_craft"
  },

  logo: "images/site/logo.png"
};

/* Default WhatsApp message shown before a customer edits it */
function buildWhatsAppLink(message) {
  const text = encodeURIComponent(message);
  return `https://wa.me/${SITE_CONFIG.whatsappNumber}?text=${text}`;
}


/* ------------------------------ CATEGORIES ------------------------------ */
const CATEGORIES = [
  { id: "greeting-cards",   name: "Handmade Greeting Cards", icon: "💌" },
  { id: "bouquets",         name: "Bouquets",                icon: "💐" },
  { id: "personalized",     name: "Personalized Gifts",      icon: "🎁" },
  { id: "diy-gifts",        name: "DIY Gifts",               icon: "✂️" },
  { id: "photo-gifts",      name: "Photo Gifts",             icon: "📸" },
  { id: "birthday",         name: "Birthday Gifts",          icon: "🎂" },
  { id: "anniversary",      name: "Anniversary Gifts",       icon: "💍" },
  { id: "special-occasion", name: "Special Occasion Gifts",  icon: "✨" }
];


/* ------------------------------- PRODUCTS -------------------------------
   category must match an "id" from CATEGORIES above.
   Set "featured: true" to show a product on the Home page.
   -------------------------------------------------------------------- */
const PRODUCTS = [
  {
    id: "p-scrapbook-frame",
    name: "Rainbow Scrapbook Photo Frame",
    category: "photo-gifts",
    price: 899,
    image: "images/products/scrapbook-frame.jpg",
    description: "A hand-painted rainbow scrapbook frame with layered paper flowers and a personalised photo pocket. Perfect for anniversaries or 'thinking of you' gifts.",
    customizable: true,
    featured: true,
    badge: "Bestseller"
  },
  {
    id: "p-heart-scrapbook",
    name: "Heart-Shaped Memory Scrapbook",
    category: "photo-gifts",
    price: 999,
    image: "images/products/heart-scrapbook.jpg",
    description: "A heart-shaped keepsake scrapbook with pull-out photo tags, perfect for celebrating a special memory or milestone.",
    customizable: true,
    featured: true
  },
  {
    id: "p-book-stack-frame",
    name: "Book Stack Photo Display",
    category: "personalized",
    price: 849,
    image: "images/products/book-stack.jpg",
    description: "A quirky stacked-books display piece with a personalised photo and message tag — a favourite for book lovers.",
    customizable: true,
    featured: true
  },
  {
    id: "p-greeting-card-love",
    name: "\"Sending You Love\" Card",
    category: "greeting-cards",
    price: 199,
    image: "images/products/card-love.jpg",
    description: "A handmade greeting card with hand-lettered text and delicate embellishments. Great for birthdays, get-well-soons or just because.",
    customizable: true,
    featured: true
  },
  {
    id: "p-bouquet-classic",
    name: "Handmade Paper Flower Bouquet",
    category: "bouquets",
    price: 1299,
    image: "images/products/bouquet-classic.jpg",
    description: "An everlasting handcrafted paper flower bouquet, made to order in your choice of colours — a keepsake that never wilts.",
    customizable: true,
    featured: true,
    badge: "Popular"
  },
  {
    id: "p-cute-gift-cards",
    name: "Cute Gift Card Set",
    category: "greeting-cards",
    price: 249,
    image: "images/products/cute-card-set.jpg",
    description: "A set of playful, cute-themed mini greeting cards — perfect as small add-ons to any gift.",
    customizable: false
  },
  {
    id: "p-anniversary-hamper",
    name: "Anniversary Memory Hamper",
    category: "anniversary",
    price: 1499,
    image: "images/products/anniversary-hamper.jpg",
    description: "A curated hamper featuring a personalised scrapbook, handwritten note and small handmade keepsakes for your special day.",
    customizable: true,
    priceOnRequest: false
  },
  {
    id: "p-birthday-explosion-box",
    name: "Birthday Explosion Box",
    category: "birthday",
    price: 1199,
    image: "images/products/explosion-box.jpg",
    description: "A surprise explosion box that pops open to reveal photos, notes and tiny decorations — a showstopper birthday gift.",
    customizable: true
  },
  {
    id: "p-diy-kit",
    name: "Beginner DIY Craft Kit",
    category: "diy-gifts",
    price: 599,
    image: "images/products/diy-kit.jpg",
    description: "Everything you need to try your hand at scrapbooking at home — curated and packed with love, with a how-to guide included.",
    customizable: false
  },
  {
    id: "p-special-occasion-frame",
    name: "Custom Occasion Wall Frame",
    category: "special-occasion",
    price: 1099,
    image: "images/products/occasion-frame.jpg",
    description: "A large personalised wall frame for weddings, baby showers or housewarmings — fully customised to the occasion.",
    customizable: true,
    priceOnRequest: true
  }
];


/* ------------------------------ TESTIMONIALS ----------------------------- */
const TESTIMONIALS = [
  {
    name: "Ananya S.",
    text: "The scrapbook Kashvi made for my parents' anniversary made everyone cry (happy tears!). The detailing is unreal for a handmade piece.",
    rating: 5
  },
  {
    name: "Rohit M.",
    text: "Ordered a birthday explosion box last minute and she still delivered on time. Quality was way beyond what I paid for.",
    rating: 5
  },
  {
    name: "Priya K.",
    text: "So easy to order over WhatsApp, and the bouquet looked even better in person than in the photos. Will be a repeat customer!",
    rating: 5
  },
  {
    name: "Simran V.",
    text: "Beautiful handmade cards, thoughtful packaging, and genuinely creative designs you can't find in shops.",
    rating: 5
  }
];


/* -------------------------------- GALLERY -------------------------------
   General showcase images — previous work, custom orders, behind the scenes.
   -------------------------------------------------------------------- */
const GALLERY = [
  { image: "images/gallery/gallery-01.jpg", caption: "Rainbow scrapbook frame" },
  { image: "images/gallery/gallery-02.jpg", caption: "Heart memory book" },
  { image: "images/gallery/gallery-03.jpg", caption: "Paper flower bouquet" },
  { image: "images/gallery/gallery-04.jpg", caption: "Custom greeting card" },
  { image: "images/gallery/gallery-05.jpg", caption: "Birthday explosion box" },
  { image: "images/gallery/gallery-06.jpg", caption: "Book stack display" },
  { image: "images/gallery/gallery-07.jpg", caption: "Anniversary hamper" },
  { image: "images/gallery/gallery-08.jpg", caption: "Cute gift card set" }
];

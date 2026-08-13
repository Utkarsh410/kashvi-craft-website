# Kashvi Craft — Website

A premium, craft-themed storefront website for Kashvi Craft (handmade greeting
cards, bouquets, DIY & personalised gifts). No build tools, no server-side
code required — it's plain HTML, CSS and JavaScript that runs in any browser
or static web host.

## Pages

| Page | File | Purpose |
|---|---|---|
| Home | `index.html` | Hero, categories, featured products, testimonials, Instagram strip |
| Shop | `shop.html` | Full product catalogue with category filters and a product detail popup |
| Gallery | `gallery.html` | Visual showcase of past work |
| About | `about.html` | Brand story, values, process |
| Contact | `contact.html` | Contact details, map, WhatsApp enquiry form |

## The only file you need to edit day-to-day: `js/data.js`

Everything that changes over time — business info, products, prices, photos,
gallery images and reviews — lives in one place: **`js/data.js`**. Open it in
any text editor.

### Update business info
At the top of the file, edit `SITE_CONFIG`:
- `whatsappNumber` — **replace this with the real WhatsApp number** (country
  code + number, no `+`, no spaces, e.g. `"919876543210"`). Every "Order
  Now" / WhatsApp button on the site uses this.
- `email`, `location`, and the `social` links (Instagram, YouTube, Facebook,
  Threads).

### Add or update a product
Find the `PRODUCTS` array. Each product looks like this:

```js
{
  id: "p-scrapbook-frame",       // must be unique, no spaces
  name: "Rainbow Scrapbook Photo Frame",
  category: "photo-gifts",       // must match an id in CATEGORIES
  price: 899,                    // in rupees, numbers only
  image: "images/products/scrapbook-frame.jpg",
  description: "A short, appealing description.",
  customizable: true,            // shows a "Customizable" tag
  featured: true,                // shows this product on the Home page
  badge: "Bestseller"            // optional small ribbon, or delete this line
}
```

To add a brand-new product, copy one of the existing blocks, paste it into
the array, and edit the values. To remove a product, delete its block.

For a fully custom / quote-only item, use `priceOnRequest: true` instead of
a `price` number.

### Add product & gallery photos
1. Save your photo into `images/products/` (for products) or
   `images/gallery/` (for the Gallery page).
2. Point the product/gallery entry's `image` field at that file, e.g.
   `images/products/my-new-photo.jpg`.

That's it — the photo appears automatically. **If a photo hasn't been added
yet, the site shows an attractive themed placeholder instead of a broken
image**, so you can add real photos gradually without anything looking
broken in the meantime.

### Update testimonials
Edit the `TESTIMONIALS` array — each entry is a name, a quote, and a rating
out of 5.

### Update the gallery
Edit the `GALLERY` array — each entry is an image path and a short caption.

## How ordering works

There's no shopping cart or payment yet (see "Future Upgrades" below). Every
"Order" / "Enquire" button opens **WhatsApp** with a pre-filled message
(product name, price, and any customization notes the customer typed), so
Kashvi Craft receives a clear, ready-to-answer enquiry. The Contact page also
has a form that does the same thing.

## Running the site locally

No installation needed — just open `index.html` in a browser. For the best
experience (and so relative links behave exactly as they will online), you
can also serve it with any static file server, for example:

```
# Python
python -m http.server 8080

# Node
npx serve .
```

Then visit `http://localhost:8080`.

## Deploying

This site is a static site — it can be deployed as-is to any static host,
for example Netlify, Vercel, GitHub Pages, or standard shared hosting (just
upload the whole folder). No database or backend is required for the
current feature set.

## Future upgrades (from the original proposal)

The current site is built to make these easy to add later without a
redesign:
- Online payments & shopping cart
- Customer accounts, coupons & discounts
- Automated order management
- WhatsApp automation
- Google Business integration
- Full SEO & analytics setup

## File structure

```
index.html          Home page
shop.html            Product catalogue
gallery.html          Gallery page
about.html            About page
contact.html          Contact page + enquiry form
css/style.css         All styling (colours & fonts defined as variables at the top)
js/data.js            <-- EDIT THIS to update products, prices, photos, info
js/main.js            Site logic (rendering, filters, modal, WhatsApp links)
images/products/      Product photos go here
images/gallery/       Gallery photos go here
images/site/          Logo & general site photos (hero, about page, etc.)
```

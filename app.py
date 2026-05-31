from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    msg = request.args.get("msg", "").lower()

    if "logo" in msg:
        return "Namaste! Main professional logo design bana sakta hu. Aapke business ka naam kya hai?"

    elif "poster" in msg:
        return "Poster design available hai. Poster kis purpose ke liye hai?"

    elif "thumbnail" in msg:
        return "YouTube Thumbnail available hai. Video kis topic par hai?"

    elif "instagram" in msg:
        return "Instagram Design available hai. Post, Story ya Reel Cover chahiye?"

    elif "banner" in msg:
        return "Banner design available hai. Banner ka size aur purpose bataye."

    elif "flyer" in msg:
        return "Flyer design available hai. Kis event ya business ke liye flyer chahiye?"
    elif "brochure" in msg:
        return "Brochure design available hai. Kitne pages ka brochure chahiye?"

    elif "business card" in msg or "visiting card" in msg:
        return "Business Card design available hai. Apna naam aur profession bataye."

    elif "youtube banner" in msg:
        return "YouTube Banner available hai. Channel ka naam bataye."

    elif "menu" in msg:
        return "Restaurant Menu design available hai. Menu details bhejiye."

    elif "wedding card" in msg:
        return "Wedding Card design available hai. Event details bhejiye."

    elif "invitation" in msg:
        return "Invitation Card design available hai. Event ka naam aur date bataye."

    elif "social media" in msg:
        return "Social Media Design Pack available hai. Kaun sa platform use karte hain?"

    elif "brand" in msg:
        return "Brand Identity Design available hai. Business category bataye."
    elif "facebook" in msg:
        return "Facebook Post aur Cover Design available hai."

    elif "linkedin" in msg:
        return "LinkedIn Banner aur Post Design available hai."

    elif "packaging" in msg:
        return "Packaging Design available hai. Product ka naam bataye."

    elif "label" in msg:
        return "Product Label Design available hai."

    elif "portfolio" in msg:
        return "Portfolio available hai. Kripya apni requirement bataye."

    elif "price" in msg or "pricing" in msg:
        return "Basic design Rs199 se start hota hai. Final price project par depend karegi."

    elif "contact" in msg:
        return "Kripya apna naam aur contact number bhejiye. Main jaldi reply karunga."

    return """
Graphic Design Assistant

Available Services:

Logo Design
Poster Design
Thumbnail Design
Instagram Design
Banner Design
Flyer Design
Brochure Design
Business Card
Visiting Card
YouTube Banner
Menu Design
Wedding Card
Invitation Card
Social Media Design
Brand Identity
Facebook Design
LinkedIn Design
Packaging Design
Label Design
Portfolio
Price
Contact
"""

if __name__ == "__main__":
    app.run(debug=True)

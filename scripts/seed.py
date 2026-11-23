"""Load sample articles.  Run:  python -m scripts.seed"""
from sqlalchemy import delete

from app.db import SessionLocal, init_db
from app.models import Article
from app.schemas import ArticleCreate
from app.service import create_article

ARTICLES = [
    ("Getting Better Sleep",
     "Keep a regular bedtime, avoid screens late in the evening, and keep your bedroom cool and dark. "
     "A calm routine helps your body wind down naturally."),
    ("Caring for a New Puppy",
     "Feed small meals several times a day, start house training early, and socialise your puppy "
     "with people and other dogs from the first weeks."),
    ("Saving Money Every Month",
     "Track every expense, set a monthly budget, automate transfers to a savings account, "
     "and cancel subscriptions you no longer use."),
    ("Fixing a Flat Bicycle Tyre",
     "Remove the wheel, pull out the inner tube, find the puncture, apply a patch, and pump it back up "
     "to the right pressure."),
    ("Brewing the Perfect Coffee",
     "Use freshly ground beans and water at about 93°C. A pour-over method gives a clean, bright cup "
     "that is perfect to start the day."),
    ("Training for Your First Marathon",
     "Increase your weekly mileage slowly, include one long run each week, and taper during the final "
     "two weeks before race day."),
    ("Growing Tomatoes at Home",
     "Plant them in full sun, water deeply at the roots, and support the vines with stakes or cages "
     "as they grow."),
    ("Learning a New Language",
     "Practise a little every day, use flashcards with spaced repetition, and talk with native speakers "
     "as early as you can."),
    ("Healthy Eating on a Budget",
     "Buy seasonal vegetables, cook large batches, and choose lentils and beans as cheap sources of protein."),
    ("Staying Productive While Working From Home",
     "Set up a dedicated workspace, keep fixed working hours, and take short breaks away from your desk."),
    ("Introduction to Python Programming",
     "Python is a beginner-friendly language. Start with variables, loops, and functions, "
     "then build small projects to practise."),
    ("Planning a Trip to Japan",
     "Buy a rail pass for long journeys, visit temples early in the morning, and try local street food in Osaka."),
]

if __name__ == "__main__":
    init_db()
    db = SessionLocal()
    try:
        db.execute(delete(Article))  # start fresh every time
        db.commit()
        for title, content in ARTICLES:
            create_article(db, ArticleCreate(title=title, content=content))
        print(f"Inserted {len(ARTICLES)} articles")
    finally:
        db.close()

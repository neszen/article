"""Load sample articles.  Run:  python -m scripts.seed"""
from app.db import Base, SessionLocal, engine, init_db
from app.models import Article
from app.schemas import ArticleCreate
from app.service import create_article

ARTICLES = [
    {
        "title": "Getting Better Sleep: A Simple Guide",
        "category": "Health",
        "author": "Priya Sharma",
        "content": """Good sleep is one of the most powerful things you can do for your health, yet most of us treat it as an afterthought. The good news is that a few small habits can make a big difference within a week.

Start with a regular bedtime. Going to bed and waking up at the same time every day, even on weekends, trains your body clock. After a few days you will notice you feel sleepy at the right time without forcing it.

Screens are the next big problem. Phones and laptops give off bright light that tells your brain it is still daytime. Try putting your phone away thirty minutes before bed and reading a paper book instead.

Finally, look at your bedroom. It should be cool, dark and quiet. Blackout curtains, a fan, or a simple eye mask are cheap changes that help you fall asleep faster and wake up less during the night.""",
    },
    {
        "title": "Caring for a New Puppy: The First Month",
        "category": "Pets",
        "author": "Arjun Mehta",
        "content": """Bringing a puppy home is exciting, but the first month sets the tone for the rest of its life. A little planning now saves a lot of chewed shoes later.

Puppies have small stomachs, so feed them three or four small meals a day at fixed times. A steady schedule also makes house training much easier, because you can predict when they will need to go outside.

Start house training on day one. Take your puppy out after every meal, after naps and after play, and praise it the moment it gets things right. Accidents will happen; stay calm and simply clean up.

Socialisation matters just as much as training. Let your puppy meet friendly people, calm older dogs, and everyday sounds like traffic and doorbells. A well-socialised puppy grows into a relaxed, confident adult.""",
    },
    {
        "title": "Saving Money Every Month Without Feeling Broke",
        "category": "Finance",
        "author": "Neha Kapoor",
        "content": """Saving is not about earning more; it is about knowing where your income goes. Most people are surprised when they see their real spending for the first time.

Begin by tracking every expense for one month. Use an app or a simple notebook. At the end of the month, group your spending into needs, wants and savings.

Next, set a realistic budget. A popular rule is 50 percent for needs, 30 percent for wants and 20 percent for savings. Adjust the numbers to your life, but give every rupee a job.

The easiest trick is automation. Set up an automatic transfer to a savings account on salary day, so the money is saved before you can spend it. Then review your subscriptions and cancel the ones you have not used in the last month.""",
    },
    {
        "title": "How to Fix a Flat Bicycle Tyre in 10 Minutes",
        "category": "DIY",
        "author": "Rohan Verma",
        "content": """A flat tyre can ruin a ride, but fixing one is a skill anyone can learn. All you need is a patch kit, two tyre levers and a pump.

First, remove the wheel from the frame. Open the brake if needed, loosen the quick-release lever or the axle nuts, and slide the wheel out.

Use the tyre levers to pull one side of the tyre off the rim, then take out the inner tube. Pump a little air into the tube and listen or feel for escaping air to find the puncture.

Roughen the area with the sandpaper from your kit, apply the glue, wait a minute, and press the patch on firmly. Check the inside of the tyre for thorns or glass, put the tube back, refit the tyre and pump it up to the pressure printed on the sidewall.""",
    },
    {
        "title": "Brewing the Perfect Cup of Coffee at Home",
        "category": "Food",
        "author": "Kavya Iyer",
        "content": """You do not need an expensive machine to make great coffee at home. Fresh beans, the right water temperature and a simple pour-over are enough.

Buy whole beans and grind them just before brewing. Ground coffee loses its aroma within minutes, so this single step makes the biggest difference to flavour.

Heat your water to around 93 degrees Celsius, just off the boil. Water that is too hot makes the coffee bitter, while water that is too cool makes it weak and sour.

Use about 15 grams of coffee for every 250 ml of water. Pour slowly in circles, let it bloom for 30 seconds, then continue pouring. The result is a clean, bright cup that is perfect for starting your day.""",
    },
    {
        "title": "Training for Your First Marathon",
        "category": "Fitness",
        "author": "Vikram Singh",
        "content": """Running a marathon is a big goal, but with a sensible plan almost anyone can reach the finish line. Most beginner plans take around 16 to 20 weeks.

The golden rule is to increase your weekly distance slowly, by no more than about ten percent each week. Going too fast is the most common cause of injury for new runners.

Each week should include one long run at an easy, conversational pace. This run teaches your body to keep going for hours and builds the endurance you will need on race day.

In the final two or three weeks, reduce your mileage. This is called tapering, and it lets your legs recover so you arrive at the start line fresh, strong and ready.""",
    },
    {
        "title": "Growing Tomatoes at Home: A Beginner's Guide",
        "category": "Gardening",
        "author": "Ananya Rao",
        "content": """Tomatoes are one of the most rewarding plants for a home gardener. Even a small balcony can produce a surprising harvest.

Choose the sunniest spot you have. Tomato plants need at least six to eight hours of direct sunlight a day to produce sweet, healthy fruit.

Water deeply at the roots rather than spraying the leaves. Wet leaves invite disease, while deep watering encourages strong roots. A layer of mulch helps keep the soil moist.

As the plants grow, support them with stakes or cages so the stems do not snap under the weight of the fruit. Pick tomatoes when they are fully coloured and slightly soft to the touch.""",
    },
    {
        "title": "Learning a New Language as an Adult",
        "category": "Education",
        "author": "Sara Thomas",
        "content": """Many adults believe it is too late to learn a new language, but research shows adults can learn quickly with the right method.

Consistency beats intensity. Fifteen minutes every day is far more effective than three hours once a week, because your brain needs regular reminders to keep new words.

Use flashcards with spaced repetition. Apps like Anki show you a word just before you are about to forget it, which makes memory much stronger.

Most importantly, start speaking early. Find a language partner or a tutor and have simple conversations, even if you make mistakes. Real conversation is where everything you studied finally comes together.""",
    },
    {
        "title": "Healthy Eating on a Tight Budget",
        "category": "Food",
        "author": "Kavya Iyer",
        "content": """Eating well does not have to be expensive. With some planning, a healthy diet can cost less than ordering takeaway every night.

Buy vegetables and fruit that are in season. They are cheaper, fresher and usually taste better than produce that has travelled across the world.

Cook in large batches. A big pot of dal, curry or soup can cover several meals, and it saves both time and gas.

Lentils, beans and chickpeas are some of the cheapest sources of protein available. Combine them with rice or roti and you have a complete, filling meal for very little.""",
    },
    {
        "title": "Staying Productive While Working From Home",
        "category": "Career",
        "author": "Rahul Nair",
        "content": """Remote work offers freedom, but without an office it is easy to lose focus. A few simple rules can keep your days productive.

Create a dedicated workspace, even if it is only a corner of a room. When you sit there, your brain knows it is time to work, and when you leave, it is easier to switch off.

Keep fixed working hours and tell your family or flatmates about them. Clear boundaries stop work from spreading into your evenings.

Take short breaks away from your desk every hour. Stretch, drink water or step outside. Regular breaks keep your energy up and actually help you get more done.""",
    },
    {
        "title": "Introduction to Python Programming",
        "category": "Technology",
        "author": "Rahul Nair",
        "content": """Python is one of the most popular programming languages in the world, and it is often the first choice for beginners because its code reads almost like English.

Start with the basics: variables to store data, if statements to make decisions, loops to repeat actions, and functions to organise your code into reusable pieces.

Once you are comfortable, build small projects. A calculator, a to-do list or a simple game will teach you more than reading tutorials alone.

Python is used for web development, data analysis, automation and artificial intelligence. Whatever direction you choose later, the fundamentals you learn now will carry over.""",
    },
    {
        "title": "Planning Your First Trip to Japan",
        "category": "Travel",
        "author": "Ananya Rao",
        "content": """Japan is a dream destination for many travellers, mixing ancient temples with modern cities. A little planning helps you make the most of every day.

If you plan to visit several cities, buy a Japan Rail Pass before you arrive. It covers most bullet train journeys and can save a lot of money.

Visit famous temples and shrines early in the morning. Places like Fushimi Inari in Kyoto are peaceful at sunrise and crowded by midday.

Do not miss the food. Osaka is famous for its street food, especially takoyaki and okonomiyaki, and convenience stores across Japan sell surprisingly good, cheap meals.""",
    },
]

if __name__ == "__main__":
    Base.metadata.drop_all(engine, tables=[Article.__table__])  # start fresh every time
    init_db()
    db = SessionLocal()
    try:
        for a in ARTICLES:
            create_article(db, ArticleCreate(**a))
        print(f"Inserted {len(ARTICLES)} articles")
    finally:
        db.close()

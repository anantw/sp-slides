# Batch 7 food close-ups.
from lib import closeup, US, FS, MD, FDAF, CDC

closeup("basics", "Orange", "orange", "1 medium orange", 15, 3.1, FS, "One orange is *about one carb choice*.", "",
    ("1 cup orange juice", "26 g", "1 orange", "15 g", "Six times the fiber.", US),
    ("Segments", "Easy snack."), ("Zest", "Flavor for cooking."),
    "Pair with a few almonds.", "Eat *an orange* instead of juice tomorrow.", "",
    "Send this to your citrus friend.", "Orange or juice?", ["fruit", "citrus"])
closeup("basics", "Pecans", "bowl", "1 ounce of pecans", 4, 2.7, FS, "An ounce of pecans has *about 4 g*.", "About 19 halves.",
    ("1 oz pretzels", "23 g", "1 oz pecans", "4 g", "Crunch swap.", FS),
    ("Toast them", "More flavor."), ("On salads", "Instead of croutons."),
    "Pair with an apple.", "Toast *pecans* for a salad this week.", "",
    "Send this to your pecan friend.", "Pecans on salads?", ["nuts", "snackideas"])
closeup("basics", "Edamame", "bowl", "1 cup of shelled edamame", 20, 7.6, US, "A cup of edamame has *almost 8 g of fiber*.", "",
    ("1 oz pretzels", "23 g", "1 cup edamame", "20 g", "More fiber and protein.", FS),
    ("Frozen", "Steam in minutes."), ("Half a cup", "About 10 g."),
    "Pair with sushi or a salad.", "Steam *a bag of edamame* this week.", "",
    "Send this to your snack friend.", "Edamame fan?", ["snackideas", "fiber"])
closeup("basics", "Mango", "berries", "1 whole mango", 35, None, FS, "A whole mango is *about 35 g*.", "",
    ("1 mango", "35 g", "½ mango", "about 18 g", "Share it.", FS),
    ("Half", "One portion."), ("Frozen chunks", "Easy portions."),
    "Pair with yogurt.", "Have *half a mango* this week.", "",
    "Send this to your mango friend.", "Mango fan?", ["fruit", "mango"])
closeup("basics", "Blackberries", "berries", "1 cup of blackberries", 14, 7.6, US, "Blackberries: *14 g and 7.6 g fiber* per cup.", "",
    ("1 cup blueberries", "21 g", "1 cup blackberries", "14 g", "More fiber.", FS),
    ("Frozen", "Cheaper."), ("In oatmeal", "Stir in."),
    "Pair with plain yogurt.", "Add *blackberries* to breakfast.", "",
    "Send this to your berry friend.", "Blackberries fan?", ["fruit", "berries"])
closeup("basics", "Tomatoes", "plate", "1 cup of chopped tomatoes", 7, None, FS, "A cup of tomatoes has *about 7 g*.", "",
    ("Side of home fries", "about 30 g", "Sliced tomatoes", "about 7 g", "Diner swap.", FS),
    ("Salads", "Everywhere."), ("Roasted", "Sweeter."),
    "Pair with eggs or mozzarella.", "Add *sliced tomatoes* to breakfast.", "",
    "Send this to your tomato friend.", "Tomatoes fan?", ["vegetables", "tomatoes"])
closeup("holidays", "Potato latkes", "plate", "1 potato pancake", 10, 1.2, FS, "One latke is *about 10 g*.", "",
    ("3 latkes", "about 31 g", "2 latkes + salad", "about 21 g", "Add a salad.", FS),
    ("Count them", "Before you start."), ("Sour cream", "Few carbs."),
    "Pair with brisket.", "Decide *your latke number* first.", "",
    "Send this to your latke friend.", "Applesauce or sour cream?", ["hanukkah", "potatoes"])
closeup("breakfast", "Waffles", "bread", "1 plain 4-inch waffle", 19, 1, FS, "One 4-inch waffle is *about 19 g*.", "",
    ("Plain waffle", "19 g", "Whole grain waffle", "13 g", "More fiber.", FS),
    ("Syrup", "13 g per tablespoon."), ("Top with yogurt", "And berries."),
    "Pair with eggs.", "Try *a whole grain waffle* this week.", "",
    "Send this to your waffle friend.", "Waffle fan?", ["breakfastideas", "waffles"])
closeup("basics", "Hummus", "bowl", "1 tablespoon of hummus", 3, 0.6, FS, "A tablespoon of hummus is *about 3 g*.", "",
    ("1 oz chips", "14 g", "Vegetables + 2 tbsp hummus", "about 9 g", "Dip swap.", FS),
    ("Portion", "Two tablespoons."), ("With vegetables", "Carrots and peppers."),
    "Pair with cucumber and peppers.", "Dip *vegetables in hummus* this week.", "",
    "Send this to your hummus friend.", "Favorite hummus flavor?", ["hummus", "snackideas"])
closeup("holidays", "Cornbread", "bread", "1 piece of cornbread", 29, None, MD, "A piece of cornbread is *about 29 g*.", "",
    ("Cornbread", "29 g", "Dinner roll", "13 g", "Smaller bread.", MD),
    ("Small piece", "Half."), ("With chili", "A classic."),
    "Pair with greens and protein.", "Cut *smaller cornbread pieces* next time.", "",
    "Send this to your cornbread friend.", "Sweet or savory cornbread?", ["cornbread", "holidayeating"])
closeup("holidays", "Dinner rolls", "bread", "1 dinner roll", 13, None, MD, "A dinner roll is *about 13 g*.", "",
    ("2 rolls", "26 g", "1 roll", "13 g", "One is enough.", MD),
    ("One roll", "Pick it."), ("Butter", "No carbs."),
    "Pair with soup or salad.", "Take *one roll* at dinner.", "",
    "Send this to your bread friend.", "How many rolls?", ["bread", "holidayeating"])
closeup("eatingout", "Mac and cheese", "bowl", "1 cup of homemade mac and cheese", 52, 2.7, FS, "A cup of mac and cheese is *about 52 g*.", "",
    ("1 cup mac and cheese", "52 g", "½ cup + broccoli", "about 31 g", "Add broccoli.", FS),
    ("Side, not main", "Half a cup."), ("Add vegetables", "Broccoli or peas."),
    "Pair with grilled chicken.", "Add *broccoli* to your mac and cheese.", "",
    "Send this to your mac and cheese friend.", "Mac and cheese fan?", ["comfortfood", "pasta"])
closeup("basics", "Saltine crackers", "box", "1 cup of saltine crackers", 32, 1.4, FS, "A cup of saltines is *about 32 g*.", "",
    ("1 cup saltines", "32 g", "5 saltines + cheese", "about 11 g", "Count them.", FS),
    ("2 g each", "Count them out."), ("With soup", "A few."),
    "Pair with cheese or tuna.", "Count *five crackers* for a snack.", "",
    "Send this to your cracker friend.", "Crackers with soup?", ["snackideas", "crackers"])
closeup("basics", "Tortilla chips", "box", "1 ounce of tortilla chips", 19, None, FS, "An ounce of tortilla chips is *about 19 g*.", "About 10 to 15 chips.",
    ("1 oz chips", "19 g", "1 cup cucumber rounds", "about 4 g", "Salsa swap.", FS),
    ("Count them", "Onto a plate."), ("Salsa", "Almost free."),
    "Pair with salsa and guacamole.", "Plate *one ounce* of chips next time.", "",
    "Send this to your chips friend.", "Tortilla chips fan?", ["snackideas", "chips"])
closeup("breakfast", "Plain yogurt", "bowl", "1 cup of plain low-fat yogurt", 17, None, FS, "Plain yogurt is *about 17 g* a cup.", "",
    ("1 cup fruit yogurt", "47 g", "1 cup plain yogurt", "17 g", "Add your own fruit.", FS),
    ("Greek", "More protein."), ("Toppings", "Berries and nuts."),
    "Pair with berries.", "Buy *plain yogurt* this week.", "",
    "Send this to your yogurt friend.", "Plain or Greek?", ["yogurt", "breakfastideas"])

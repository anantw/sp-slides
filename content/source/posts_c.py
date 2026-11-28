from lib import *

# ================================================================ NEW DIAGNOSIS
post("newdx", "First week after diagnosis", "Just diagnosed", [
 H("Just diagnosed? You *don't* have to change everything this week.", "Start with these.", "plate", "Save this"),
 P("You are not starting from zero", "Most people already eat foods that fit. Small changes add up."),
 P("Learn one unit", "One carb choice is 15 g. That one idea makes labels and plates easier."),
 S("15 g", "is one carb choice", "", CDC),
 P("Use the plate method", "Half vegetables, one quarter protein, one quarter carb foods on a 9-inch plate."),
 P("Swap the drinks first", "Sweet drinks are often the easiest place to start."),
 S("39 g", "carbs in one 12-ounce can of cola", "", US, "drink"),
 P("Write down questions", "Bring them to your care team. Diabetes education classes help too."),
 T("This week, change *just one thing*.", "The drink is a good place to start."),
], "Send this to someone who was just diagnosed.", "What was the first change you made?", ["newlydiagnosed", "diabetesbasics"])

post("newdx", "Grocery list for week one", "Just diagnosed", [
 H("A first grocery list that *makes the week easier*.", "Simple, familiar foods.", "box"),
 LI("Vegetables", "Bagged salad", "Frozen broccoli", "Baby carrots", "Peppers", "Green beans", "Cauliflower rice"),
 LI("Protein", "Eggs", "Chicken breasts or thighs", "Canned tuna or salmon", "Plain Greek yogurt", "Cheese", "Tofu or beans"),
 LI("Carb foods", "Whole grain bread", "Oats", "Brown rice", "Berries", "Apples", "Canned beans"),
 LI("Drinks", "Sparkling water", "Unsweetened tea", "Milk or unsweetened alternative", "Coffee"),
 P("Read one label per trip", "Pick one item and read the label in the store."),
 S("15 g", "fiber in 1 cup of black beans", "Canned beans are cheap and filling.", US, "bowl"),
 T("Use this list for *your next shop*.", "Screenshot it now."),
], "Send this to someone shopping after a new diagnosis.", "What is always in your cart?", ["newlydiagnosed", "groceryshopping"])

post("newdx", "Words you will hear", "Just diagnosed", [
 H("New words after diagnosis, *in plain English*.", "A quick glossary.", "label"),
 P("Carbohydrate", "Sugar, starch and fiber in food. Found in grains, fruit, milk, starchy vegetables and sweets."),
 P("Carb choice", "15 grams of carbohydrate. Used to count portions."),
 S("15 g", "is one carb choice", "Two slices of bread is about two choices.", CDC),
 P("Added sugars", "Sugar put into food during processing or cooking. Listed on labels."),
 P("Fiber", "The part of plants your body does not fully digest. It slows a meal down."),
 P("Plate method", "A visual way to build meals with no counting."),
 P("Your care team", "The people who help with your plan. Ask them anything on this list."),
 T("Save this and *share one word* you just learned.", "It helps to say it out loud."),
], "Send this to someone learning the diabetes words.", "Which word confused you most?", ["newlydiagnosed", "diabetesbasics"])

post("newdx", "Prediabetes basics", "Prediabetes", [
 H("Prediabetes? *Food changes* are a great place to start.", "Simple steps, no extremes.", "plate"),
 P("You found out early", "Many people with prediabetes don't know they have it."),
 P("Start with drinks", "Swapping sweet drinks is often the easiest change."),
 SW("Sweet tea, 1 cup", "23 g carbs", "Unsweet tea", "about 1 g", "Add lemon or mint.", FS),
 P("Fill half the plate with vegetables", "It adds fiber and volume."),
 P("Move after meals", "A short walk after eating is an easy habit."),
 S("15 g", "fiber in 1 cup of black beans", "Beans are filling and cheap.", US, "bowl"),
 T("Pick *one change* to start this week.", "Drinks, plate or a walk."),
], "Send this to someone with prediabetes.", "Which step would you start with?", ["prediabetes", "newlydiagnosed"])

post("newdx", "Talking to family about it", "Just diagnosed", [
 H("How to tell your family *what actually helps*.", "Scripts you can use.", "plate"),
 P("Be specific", "Tell them one thing that helps, like having water on the table."),
 P("Ask for no food police", "You can say: please don't comment on my plate."),
 P("Invite them in", "Ask them to try the plate method with you for a week."),
 LI("Things family can do", "Keep sweet drinks out of the fridge", "Serve vegetables first", "Make a dessert to share", "Walk together after dinner", "Learn to read labels"),
 LN("Support, not *supervision*.", ""),
 P("It's a family change", "Many of these habits help everyone at the table."),
 T("Tell your family *one specific thing* that would help.", "Just one."),
], "Send this to your family group chat.", "What would help you most from family?", ["newlydiagnosed", "familysupport"])

post("newdx", "First restaurant meal after diagnosis", "Just diagnosed", [
 H("Your first meal out *after diagnosis*. Here is a plan.", "You can still enjoy it.", "plate"),
 P("Look at the menu ahead", "Pick your meal before you arrive."),
 P("Start with protein", "Grilled, roasted or baked protein is a solid base."),
 P("Ask for a swap", "Trade fries for a vegetable or salad."),
 S("50 g", "carbs in a medium order of fries", "", FS),
 P("Box half", "Restaurant portions are often two servings."),
 P("Drink water", "Or unsweet tea. Skip the refills of soda."),
 T("Look at a menu online *before* your next meal out.", "Choose before you sit down."),
], "Send this to someone eating out after a diagnosis.", "Where would you eat out first?", ["newlydiagnosed", "eatingout"])

# ================================================================ LIFE
post("life", "The 3 pm slump snack", "Everyday life", [
 H("The *3 pm slump* is real. Here is a better snack.", "Ideas with protein and fiber.", "cup"),
 LI("Snack pairs", "Apple and peanut butter", "Cheese and whole grain crackers", "Greek yogurt and berries", "Hummus and vegetables", "A hard-boiled egg and a clementine", "A small handful of nuts"),
 S("19 g", "carbs in 1 medium apple", "Plus about 3 g of fiber.", FS, "apple"),
 S("3 g", "carbs in 1 tablespoon of hummus", "", FS),
 P("Plan it at lunch", "Pack the snack in the morning so the vending machine isn't the plan."),
 P("Check your water", "Thirst can feel like a snack craving."),
 P("Move for two minutes", "Stand, stretch or walk to refill water."),
 T("Pack *tomorrow's 3 pm snack* tonight.", "Pick one pair."),
], "Send this to your afternoon snack buddy at work.", "What do you reach for at 3 pm?", ["snackideas", "worklife"])

post("life", "Night shift eating", "Everyday life", [
 H("Working nights? Plan meals around *your shift*, not the clock.", "", "cup"),
 P("Have a main meal before work", "A real meal before the shift makes the night easier."),
 P("Pack the middle snack", "Bring a protein snack for the slow hours."),
 LI("Pack-ahead ideas", "Chicken and rice bowl", "Egg muffins", "Greek yogurt", "Cut vegetables and hummus", "Cheese sticks", "Nuts"),
 P("Skip the vending run", "Planned food beats whatever is lit up at 3 am."),
 S("39 g", "carbs in a 12-ounce cola from the machine", "", US, "drink"),
 P("Talk to your care team", "Shift work can affect medicine timing. Ask about your schedule."),
 T("Prep *two shift meals* on your day off.", "Label them with the day."),
], "Send this to a coworker on nights.", "What do you eat on a night shift?", ["nightshift", "worklife"])

post("life", "Meal prep Sunday", "Everyday life", [
 H("One hour on Sunday makes the *whole week easier*.", "Here is the plan.", "bowl"),
 P("Cook one protein", "Bake a tray of chicken or cook a pot of beans."),
 P("Roast one tray of vegetables", "Broccoli, peppers, onions and zucchini."),
 P("Measure the carbs", "Portion rice or potatoes into one-cup containers."),
 S("45 g", "carbs in 1 cup of cooked rice", "Pre-portioned is easier to count.", US, "bowl"),
 P("Wash fruit", "Ready fruit gets eaten. Unwashed fruit gets forgotten."),
 P("Build five boxes", "Vegetables, protein and a measured carb in each."),
 T("This Sunday, prep *one protein and one vegetable tray*.", "That is enough to start."),
], "Send this to your meal prep partner.", "What do you meal prep?", ["mealprep", "everydaylife"])

post("life", "Movie night snacks", "Everyday life", [
 H("Movie theater popcorn vs *home popcorn*.", "Same movie, very different bowl.", "bowl"),
 S("19 g", "carbs in 3 cups of air-popped popcorn", "With nearly 4 g of fiber.", US, "bowl"),
 P("Theater sizes are huge", "A large tub can hold many times that portion, plus butter topping."),
 P("Make it at home", "Air-popped popcorn with a little oil and seasoning."),
 P("Season it up", "Parmesan, chili powder, cinnamon or everything seasoning."),
 P("Skip the candy box", "Or share one with the group."),
 S("39 g", "carbs in a 12-ounce regular soda", "Theater cups are often much bigger.", US, "drink"),
 T("Next movie night, make *3 cups of popcorn* at home.", "Season it your way."),
], "Send this to your movie night partner.", "Sweet or salty popcorn?", ["movienight", "snackideas"])

post("life", "Hunger or boredom", "Everyday life", [
 H("Is it *hunger* or just boredom?", "A quick check before snacking.", "cup"),
 P("When did you last eat?", "If it was under two hours ago, it may not be hunger."),
 P("Would you eat an apple?", "If only chips sound good, it may be a craving."),
 P("Drink water first", "Wait ten minutes and check again."),
 P("Change the room", "Boredom snacking often happens in front of a screen."),
 LI("If you're truly hungry", "Greek yogurt", "A boiled egg", "Vegetables and hummus", "A small handful of nuts", "Cheese and an apple"),
 S("19 g", "carbs in a medium apple", "", FS, "apple"),
 T("Next time you want a snack, ask *the apple question*.", "Would an apple sound good?"),
], "Send this to your late-night snack friend.", "When do you snack most?", ["mindfuleating", "snackideas"])

post("life", "Grocery store layout", "Everyday life", [
 H("Grocery stores are designed to *slow you down* in the aisles.", "Shop with a plan.", "box"),
 P("Start in produce", "Fill half the cart first, like the plate."),
 P("Then protein and dairy", "Eggs, plain yogurt, cheese, meat and fish."),
 P("Pick aisles with a list", "Beans, oats, whole grains and canned fish."),
 P("End caps are ads", "The displays at aisle ends are often paid placements."),
 P("Eye level is pricey", "Look up and down for store brands."),
 L("carbs", "Read one label per trip", "Compare two products by Total Carbohydrate per serving."),
 T("Next shop, *start in produce* and fill half the cart.", "Then go to protein."),
], "Send this to your grocery shopping partner.", "Which aisle do you shop first?", ["groceryshopping", "everydaylife"])

# ================================================================ BREAKFAST
post("breakfast", "The cereal aisle", "Breakfast check", [
 H("A cereal bowl can hold *two or three* servings.", "What the box says vs your bowl.", "box"),
 L("serving", "Check the serving size", "Many cereals list ¾ cup or 1 cup. Most bowls hold more."),
 S("40 g", "carbs in ½ cup of regular granola", "", FS, "bowl"),
 S("28 g", "carbs in 1 cup of cooked oatmeal", "With about 4 g of fiber.", US, "bowl"),
 L("fiber", "Look for 3 g fiber or more", "Higher fiber cereals tend to keep you fuller."),
 L("added", "Compare added sugars", "Some cereals have more than 10 g of added sugar per serving."),
 P("Measure once", "Pour your usual bowl into a measuring cup. Compare to the label."),
 T("Measure your *usual cereal bowl* tomorrow.", "Then compare to the serving size."),
], "Send this to your cereal-every-morning friend.", "What cereal is in your pantry?", ["breakfastideas", "nutritionlabel"])

post("breakfast", "Five breakfasts under 30 g", "Breakfast ideas", [
 H("Five breakfasts with *about 30 g of carbs* or less.", "Quick and filling.", "plate"),
 P("Eggs and one toast", "Two eggs, one slice of whole wheat toast. About 13 g."),
 P("Yogurt and berries", "Plain Greek yogurt with 1 cup of strawberries. About 20 g."),
 P("Oatmeal with nuts", "One cup of cooked oatmeal with walnuts. About 28 g."),
 P("Cottage cheese and fruit", "Half a cup of cottage cheese and a small apple."),
 P("Veggie omelet", "Eggs, peppers, spinach and cheese with a small orange."),
 S("28 g", "carbs in 1 cup of cooked oatmeal", "", US, "bowl"),
 T("Try *one new breakfast* from this list this week.", "Screenshot it for the grocery list."),
], "Send this to someone stuck on the same breakfast.", "Which one would you try?", ["breakfastideas", "carbcounting"])

post("breakfast", "Pancakes vs waffles", "Breakfast check", [
 H("Pancakes or waffles: *which stacks up*?", "Same plate, different numbers.", "bread"),
 S("17 g", "carbs in 2 plain 4-inch pancakes", "", FS, "bread"),
 S("19 g", "carbs in 1 plain 4-inch waffle", "", FS, "bread"),
 S("13 g", "carbs in 1 whole grain 4-inch waffle", "", FS, "bread"),
 S("13 g", "carbs in 1 tablespoon of maple syrup", "The syrup is often the bigger number.", FS),
 P("Top with fruit and yogurt", "Berries and yogurt instead of more syrup."),
 P("Add eggs on the side", "Protein makes two pancakes enough."),
 T("Next pancake morning, *measure one tablespoon* of syrup.", "Add berries on top."),
], "Send this to whoever makes weekend pancakes.", "Pancakes or waffles?", ["breakfastideas", "brunch"])

post("breakfast", "Coffee shop breakfast", "Breakfast check", [
 H("The coffee shop breakfast: *muffin, latte, done*.", "Here is what that adds up to.", "cup"),
 P("Bakery muffins are big", "Many coffee shop muffins are two or three servings."),
 S("12 g", "carbs in 1 cup of milk", "A large latte can hold two cups.", MICH, "drink"),
 P("Flavor syrups add up", "Each pump of syrup adds sugar."),
 P("Pick a protein option", "Egg bites, a breakfast sandwich or Greek yogurt."),
 P("Order the smaller size", "A small latte has half the milk of a large."),
 P("Half the muffin", "Save half for tomorrow."),
 T("Next coffee run, choose *one protein item*.", "Skip the muffin or split it."),
], "Send this to your coffee run buddy.", "What is your coffee shop order?", ["coffee", "breakfastideas"])

post("breakfast", "Overnight oats", "Breakfast ideas", [
 H("Overnight oats you can make in *two minutes* tonight.", "And the numbers.", "bowl"),
 S("28 g", "carbs in 1 cup of cooked oatmeal", "About ½ cup dry oats.", US, "bowl"),
 P("Base", "Half a cup of oats with half a cup of milk or unsweetened alternative."),
 P("Protein", "Add a few spoons of Greek yogurt or a scoop of protein powder."),
 P("Fiber", "Add chia seeds or ground flax."),
 P("Fruit", "Half a cup of berries on top."),
 S("8 g", "fiber in 1 cup of raspberries", "", FS, "berries"),
 T("Make *one jar* of overnight oats tonight.", "Grab it on the way out tomorrow."),
], "Send this to your busy-morning friend.", "What do you put in your oats?", ["breakfastideas", "mealprep"])

post("breakfast", "Breakfast sandwich builder", "Breakfast ideas", [
 H("Build a breakfast sandwich that *keeps you full* till lunch.", "", "bread"),
 P("Choose your base", "English muffin, one slice of toast, or a small tortilla."),
 S("11 g", "carbs in a 6-inch corn tortilla", "", TAMU, "bread"),
 P("Add egg", "One or two eggs, any style."),
 P("Add vegetables", "Spinach, tomato, peppers or onions."),
 P("Add flavor", "Cheese, avocado, salsa or hot sauce."),
 P("Make them ahead", "Wrap and freeze a batch for busy mornings."),
 T("Make *a batch of four* breakfast sandwiches this weekend.", "Freeze them for the week."),
], "Send this to someone who skips breakfast because of time.", "What's in your ideal breakfast sandwich?", ["breakfastideas", "mealprep"])

# ================================================================ SWEETS
post("sweets", "Dessert you can plan for", "Sweet plan", [
 H("You can still have dessert. *Plan it in*.", "Here is how people do it.", "box"),
 P("Choose your dessert night", "Planning ahead makes it a choice, not a slip."),
 P("Trade, don't add", "Skip the bread or second starch at that meal."),
 S("21 g", "carbs in ⅔ cup of a regular vanilla ice cream", "Varies by brand.", FS, "cup"),
 P("Smaller bowl", "Use a small bowl or a mug for dessert."),
 P("Share it", "Split restaurant desserts. They are often huge."),
 P("Savor it", "Eat it slowly, sitting down, without a screen."),
 T("Pick *one dessert night* this week.", "Plan the rest of that meal around it."),
], "Send this to your dessert partner.", "What dessert would you plan for?", ["dessert", "sweettooth"])

post("sweets", "Ice cream by the label", "Sweet plan", [
 H("The ice cream serving is now *⅔ cup*.", "Read it before you scoop.", "cup"),
 P("The serving grew", "FDA changed the reference amount from ½ cup to ⅔ cup."),
 P("Pints have two columns", "A pint can show numbers per serving and per container."),
 S("21 g", "carbs in ⅔ cup of a regular vanilla ice cream", "", FS, "cup"),
 S("16 g", "carbs in ⅔ cup of a lighter vanilla", "Brands vary a lot. Compare labels.", FS, "cup"),
 L("serving", "Check the serving", "Then measure ⅔ cup once to see the real portion."),
 L("added", "Check added sugars", "Light versions often have less, but not always."),
 T("Measure *⅔ cup* of ice cream into a bowl.", "Is it bigger or smaller than you thought?"),
], "Send this to your ice cream buddy.", "What is your ice cream flavor?", ["dessert", "nutritionlabel"])

post("sweets", "Chocolate, measured", "Sweet plan", [
 H("A few squares of dark chocolate can *fit the plan*.", "How to make it work.", "box"),
 P("Choose darker", "Darker chocolate usually has less sugar per square."),
 L("serving", "Check the serving", "Bars often list two or three servings."),
 L("added", "Compare added sugars", "Put two bars side by side and compare."),
 P("Pair with nuts", "A few almonds with chocolate makes it last."),
 P("Pre-portion", "Break a bar into squares and store them separately."),
 P("Enjoy it slowly", "Let it melt. One square goes further that way."),
 T("Break your next chocolate bar into *single squares*.", "Store them separately."),
], "Send this to your chocolate friend.", "Milk or dark chocolate?", ["chocolate", "sweettooth"])

post("sweets", "Cookies by the number", "Sweet plan", [
 H("How many cookies is *one serving*?", "Read the box.", "box"),
 L("serving", "Start with the serving", "Many boxes list 2 or 3 cookies."),
 L("carbs", "Check Total Carbohydrate", "Small cookies can still have 10 g or more each."),
 S("13 g", "carbs in 1 regular slice of bread", "Compare: some single cookies match a slice of bread.", FS, "bread"),
 P("Put them on a plate", "Eating from the box makes portions vanish."),
 P("Pair with milk or nuts", "Protein makes one or two feel like enough."),
 P("Freeze the rest", "Frozen cookies take more effort to grab."),
 T("Plate *one serving* of cookies next time.", "Put the box away first."),
], "Send this to the cookie jar keeper.", "Crunchy or soft cookies?", ["dessert", "sweettooth"])

post("sweets", "Birthday cake plan", "Sweet plan", [
 H("It is a birthday. *Have the cake*. Here is how.", "", "box"),
 P("Skip the other starches", "Save room by passing on bread or chips."),
 P("Ask for a thin slice", "A thin slice still counts as celebrating."),
 P("Scrape some frosting", "Frosting holds a lot of the sugar."),
 P("Eat it slowly", "Talk, sip water, enjoy."),
 P("Walk after", "A short walk with the birthday crew."),
 S("41 g", "carbs in a slice of pumpkin pie", "Holiday desserts often land between 40 and 65 g.", MD, "box"),
 T("At the next birthday, ask for a *thin slice*.", "Then enjoy it."),
], "Send this to someone with a birthday coming up.", "What cake do you always want?", ["birthday", "dessert"])

post("sweets", "Candy dish at work", "Sweet plan", [
 H("The *candy dish* at work gets you twice a day.", "Here is how to win.", "box"),
 P("Move it out of sight", "Ask to move the dish off your path."),
 P("Keep your own snack", "Have nuts or fruit at your desk."),
 P("Pick one, not a handful", "Decide your number before you reach."),
 P("Notice the trigger", "Is it the walk past, the meeting, or boredom?"),
 LI("Desk snacks", "Almonds", "Cheese sticks", "Apples", "Clementines", "Roasted chickpeas", "Jerky"),
 S("19 g", "carbs in a medium apple", "", FS, "apple"),
 T("Stock your desk with *one snack* you like.", "Then walk past the dish."),
], "Send this to your work friend.", "Is there a candy dish at your work?", ["worklife", "sweettooth"])

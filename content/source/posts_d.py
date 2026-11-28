from lib import *

# ================================================================ CULTURE
post("culture", "Tortillas compared", "Your food, your culture", [
 H("Corn or flour tortilla? *The size* matters most.", "Keep the food you grew up with.", "bread"),
 S("11 g", "carbs in a 6-inch corn tortilla", "", TAMU, "bread"),
 P("Flour tortillas run bigger", "Burrito-size flour tortillas can be 10 inches or more and carry far more carbs."),
 S("41 g", "carbs in 1 cup of black beans", "With 15 g of fiber.", US, "bowl"),
 S("45 g", "carbs in 1 cup of white rice", "", US, "bowl"),
 P("Rice or beans", "Pick one with tacos. Beans bring the fiber."),
 P("Fill them up", "Meat, grilled vegetables, salsa and cabbage."),
 T("Next taco night, try *two corn tortillas* with lots of filling.", "Beans on the side."),
], "Send this to your taco night family.", "Corn or flour?", ["mexicanfood", "culturalfood"])

post("culture", "Rice cultures", "Your food, your culture", [
 H("Rice at every meal? *Keep it*. Adjust the scoop.", "A few ideas.", "bowl"),
 S("45 g", "carbs in 1 cup of cooked white rice", "", US, "bowl"),
 S("15 g", "carbs in ⅓ cup of white rice", "One carb choice.", US, "bowl"),
 P("Measure once", "Know what your usual scoop holds."),
 P("Use a smaller bowl", "A rice bowl that holds one cup makes it automatic."),
 P("More vegetables and protein", "Fill more of the table with stir-fried greens, fish, tofu or eggs."),
 P("Mix rices", "Some families mix in brown rice or add beans."),
 T("This week, try a *smaller rice bowl* at dinner.", "Add a second vegetable dish."),
], "Send this to your family that eats rice daily.", "How often is rice on your table?", ["rice", "culturalfood"])

post("culture", "Indian plate", "Your food, your culture", [
 H("Roti, rice and dal: *how they compare*.", "Keep the plate, tune the portions.", "plate"),
 S("37 g", "carbs in 1 cup of cooked lentils", "With about 15 g of fiber.", FS, "bowl"),
 S("45 g", "carbs in 1 cup of cooked white rice", "", US, "bowl"),
 P("Rotis vary in size", "A thin small roti carries fewer carbs than a thick large one."),
 P("Roti or rice", "Choosing one at a meal makes a big difference."),
 P("More sabzi", "Fill half the plate with vegetable dishes."),
 P("Add protein", "Dal, paneer, chicken, fish or yogurt."),
 T("At your next dinner, pick *roti or rice*, not both.", "Add an extra sabzi."),
], "Send this to your family group chat.", "Roti or rice at your dinner?", ["indianfood", "culturalfood"])

post("culture", "Soul food sides", "Your food, your culture", [
 H("Sunday dinner sides, *by the numbers*.", "Keep the tradition, plan the plate.", "plate"),
 S("52 g", "carbs in 1 cup of homemade mac and cheese", "", FS, "bowl"),
 S("29 g", "carbs in 1 piece of cornbread", "", MD, "bread"),
 S("9 g", "carbs in 1 cup of collard greens", "", MD, "plate"),
 S("37 g", "carbs in ½ cup of sweet potato casserole", "", MD, "plate"),
 P("Greens fill the half", "Collards and green beans are the low end of the table."),
 P("Pick one rich side", "Mac and cheese or cornbread or yams. Half a cup of your favorite."),
 T("This Sunday, fill *half the plate* with greens first.", "Then choose one favorite side."),
], "Send this to whoever cooks Sunday dinner.", "Which side is a must at your table?", ["soulfood", "culturalfood"])

post("culture", "Noodle soup", "Your food, your culture", [
 H("Noodle soup is mostly *noodles*. Here is how to balance it.", "", "bowl"),
 S("44 g", "carbs in 1 cup of cooked rice noodles", "", FS, "bowl"),
 P("Restaurant bowls are big", "A large bowl can hold two or more cups of noodles."),
 P("Ask for more vegetables", "Extra bean sprouts, greens and herbs."),
 P("Add protein", "Extra chicken, beef, tofu or egg."),
 P("Leave some noodles", "Eat the toppings and broth, leave a portion of noodles."),
 P("Sauces count", "Sweet sauces like hoisin add about 7 g per tablespoon."),
 T("At your next noodle bowl, *ask for extra vegetables*.", "Leave some noodles behind."),
], "Send this to your noodle soup friend.", "Pho, ramen or another favorite?", ["noodles", "culturalfood"])

post("culture", "Middle Eastern mezze", "Your food, your culture", [
 H("A mezze table can *fit well*. Here is how.", "Dips, salads and bread.", "plate"),
 S("3 g", "carbs in 1 tablespoon of hummus", "", FS),
 S("33 g", "carbs in 1 white pita", "", FS, "bread"),
 P("Salads first", "Tabbouleh, fattoush and cucumber salads fill the plate."),
 P("Dip with vegetables", "Cucumbers, peppers and carrots work with hummus."),
 P("Half a pita", "Tear half and save the rest."),
 P("Grilled protein", "Kebabs, chicken or fish complete the plate."),
 T("At your next mezze, *start with salads* and grilled protein.", "Then half a pita."),
], "Send this to your mezze night friend.", "What's on your mezze table?", ["culturalfood", "eatingout"])

# ================================================================ BUDGET
post("budget", "Cheap foods that fill", "On a budget", [
 H("Eating well on a budget is *possible*. Start here.", "Cheap, filling staples.", "box"),
 LI("Budget staples", "Dry or canned beans", "Eggs", "Oats", "Frozen vegetables", "Canned tuna", "Cabbage and carrots"),
 S("15 g", "fiber in 1 cup of black beans", "Among the cheapest fiber you can buy.", US, "bowl"),
 S("37 g", "carbs in 1 cup of cooked lentils", "With 15 g fiber and plenty of protein.", FS, "bowl"),
 P("Frozen is fine", "Frozen vegetables are picked ripe and last for months."),
 P("Store brands", "Same food, lower price. Compare labels."),
 P("Cook in batches", "A pot of beans or soup lasts days."),
 T("Add *one bag of dry beans* to your next shop.", "Cook a pot this week."),
], "Send this to someone eating on a budget.", "What is your favorite cheap meal?", ["budgetmeals", "groceryshopping"])

post("budget", "Frozen vegetables", "On a budget", [
 H("Frozen vegetables are *not second best*.", "Why they work so well.", "box"),
 P("Picked ripe", "Frozen vegetables are usually frozen soon after harvest."),
 P("Nothing goes to waste", "Use a cup, put the rest back."),
 S("5 g", "is about the carbs in a serving of non-starchy vegetables", "1 cup raw or ½ cup cooked.", CDC, "plate"),
 LI("Freezer staples", "Broccoli", "Green beans", "Spinach", "Cauliflower rice", "Stir-fry mix", "Peppers and onions"),
 P("Check the bag", "Plain vegetables are best. Sauced ones add sodium and sugar."),
 P("Roast from frozen", "High heat, a little oil, 20 minutes."),
 T("Buy *two bags* of frozen vegetables this week.", "Add one to dinner each night."),
], "Send this to someone who thinks frozen is worse.", "What frozen vegetable do you always have?", ["budgetmeals", "vegetables"])

post("budget", "Eggs every way", "On a budget", [
 H("Eggs are cheap, fast and have *almost no carbs*.", "Ten-minute meals.", "plate"),
 P("Scrambled with vegetables", "Add frozen spinach or peppers."),
 P("Egg muffins", "Bake eggs with vegetables in a muffin tin for the week."),
 P("Hard-boiled", "Boil a dozen. Snacks for days."),
 P("Fried rice, flipped", "Mostly vegetables and egg, a little rice."),
 S("15 g", "carbs in ⅓ cup of rice", "A little rice goes far with eggs.", US, "bowl"),
 P("Shakshuka", "Eggs poached in tomato sauce with spices."),
 T("Make a *dozen hard-boiled eggs* this week.", "Snacks and breakfast sorted."),
], "Send this to your budget cooking friend.", "How do you like your eggs?", ["budgetmeals", "eggs"])

post("budget", "Canned food aisle", "On a budget", [
 H("The canned aisle has *some of the best* budget foods.", "What to grab.", "box"),
 LI("Grab these", "Black beans", "Chickpeas", "Tuna or salmon", "Diced tomatoes", "Lentils", "Green beans"),
 S("54 g", "carbs in 1 cup of canned chickpeas", "With lots of fiber and protein.", FS, "bowl"),
 P("Rinse beans", "Rinsing cuts some of the sodium."),
 L("sodium", "Check sodium", "Look for no salt added or low sodium versions."),
 L("added", "Check fruit cans", "Fruit in juice or water instead of syrup."),
 P("Quick meals", "Bean salad, tuna salad, lentil soup."),
 T("Grab *two cans of beans* on your next shop.", "Rinse and add to a salad."),
], "Send this to someone stocking a pantry.", "What canned food do you always have?", ["budgetmeals", "pantry"])

post("budget", "Unit price", "On a budget", [
 H("The price tag hides the *unit price*. Read it.", "Save money on the same food.", "label"),
 P("Look at the small print", "Shelf tags show price per ounce or per pound."),
 P("Bigger isn't always cheaper", "Compare unit prices, not package prices."),
 P("Store brands", "Often the same food at a lower price."),
 P("Whole beats cut", "Whole carrots and whole chickens cost less than pre-cut."),
 P("Buy oats in bulk", "Plain oats are cheap. Flavored packets cost more and add sugar."),
 S("28 g", "carbs in 1 cup of cooked oatmeal", "", US, "bowl"),
 T("On your next shop, *compare unit prices* on one item.", "Pick the cheaper per ounce."),
], "Send this to your coupon friend.", "Do you check unit prices?", ["budgetmeals", "groceryshopping"])

# ================================================================ FAMILY
post("family", "Cooking one meal for everyone", "Family table", [
 H("One dinner for the whole family. *No separate meals*.", "Build it like this.", "plate"),
 P("Same base, different plates", "Everyone gets protein and vegetables. Carbs are served on the side."),
 P("Build-your-own nights", "Tacos, bowls and salads let everyone choose."),
 S("11 g", "carbs in a 6-inch corn tortilla", "Taco nights make portions visible.", TAMU, "bread"),
 P("Vegetables on the table first", "Hungry kids eat what is there."),
 P("Water at the table", "Everyone drinks the same."),
 P("Nobody is on a diet", "It's just how the family eats."),
 T("Plan *one build-your-own dinner* this week.", "Tacos or bowls."),
], "Send this to the family cook.", "What dinner works for your whole family?", ["familymeals", "diabetessupport"])

post("family", "Kids' snacks", "Family table", [
 H("Kid snacks are often *mostly sugar*. Easy upgrades.", "", "box"),
 P("Pouches and fruit snacks", "Many are mostly sugar with little fiber."),
 LI("Upgrades", "Apple slices and peanut butter", "Cheese and crackers", "Yogurt with berries", "Popcorn", "Hummus and carrots", "Hard-boiled eggs"),
 S("19 g", "carbs in 3 cups of air-popped popcorn", "A big bowl with fiber.", US, "bowl"),
 P("Let them help", "Kids eat what they pick and prep."),
 P("Keep it at eye level", "Fruit on the counter, sweets on a high shelf."),
 L("added", "Check added sugars", "Compare two snacks side by side."),
 T("Put a *fruit bowl* on the counter today.", "See what disappears."),
], "Send this to a parent in your life.", "What snack do your kids love?", ["kidsnacks", "familymeals"])

post("family", "Grandparents and sweets", "Family table", [
 H("Grandma shows love with *food*. Here is how to talk about it.", "", "box"),
 P("Thank her first", "Appreciate the love behind the food."),
 P("Suggest a shared activity", "Cook a meal together instead of baking sweets."),
 P("Offer a swap", "Fruit for dessert, or a small slice to share."),
 P("Keep it kind", "One clear request works better than a list."),
 LN("The love isn't the cake. *It's the time*.", ""),
 P("Bring a dish", "Bring a vegetable side you like to family meals."),
 T("Ask a grandparent to *cook a meal with you*.", "Learn their recipe."),
], "Send this to your family group chat.", "What does your grandma always make?", ["family", "diabetessupport"])

post("family", "Family walk after dinner", "Family table", [
 H("A 10-minute walk after dinner is a *family habit* worth starting.", "", "plate"),
 P("Right after eating", "Many people find a short walk after meals helpful."),
 P("Everyone comes", "Kids, partners, dogs."),
 P("No phones", "Talk about the day."),
 P("Rain plan", "Dance in the kitchen or walk the hallway."),
 P("Start small", "Ten minutes is enough."),
 P("Ask your care team", "They can tell you what kind of movement fits you."),
 T("Tonight, walk *10 minutes* after dinner.", "Bring someone."),
], "Send this to your household.", "Do you walk after dinner?", ["familyhabits", "walking"])

# ================================================================ TRAVEL
post("travel", "Airport eating", "On the go", [
 H("Airport food is *pricey and starchy*. Plan ahead.", "", "box"),
 P("Pack snacks", "Nuts, cheese, cut vegetables and fruit go through security."),
 P("Empty water bottle", "Fill it after security."),
 P("Look for protein", "Egg bites, salads with chicken, or a wrap."),
 S("57 g", "carbs in a large bagel", "The classic airport breakfast.", FS, "bread"),
 P("Skip the pastry case", "Or share one."),
 P("Walk the terminal", "You'll sit for hours. Move while you can."),
 T("Pack *two snacks* for your next flight.", "Protein and fruit."),
], "Send this to your travel buddy.", "What do you eat at the airport?", ["travel", "airport"])

post("travel", "Road trip snacks", "On the go", [
 H("Gas station snacks for a *road trip*, ranked smart.", "", "box"),
 LI("Grab these", "Nuts", "Jerky", "Cheese sticks", "Hard-boiled eggs", "Fruit", "Water"),
 S("23 g", "carbs in 1 ounce of hard pretzels", "Often seen as light, still 23 g.", FS, "box"),
 S("39 g", "carbs in a 12-ounce can of cola", "", US, "drink"),
 P("Pack a cooler", "Sandwiches, cut vegetables and yogurt."),
 P("Stop and walk", "Every two hours, stretch for a few minutes."),
 P("Plan meal stops", "Choose a restaurant ahead instead of the next exit."),
 T("Pack a *small cooler* for your next road trip.", "Snacks you chose."),
], "Send this to your road trip partner.", "What's your road trip snack?", ["roadtrip", "travel"])

post("travel", "Hotel breakfast buffet", "On the go", [
 H("The hotel buffet has *waffles, bagels and juice*. Build better.", "", "plate"),
 P("Walk the whole buffet first", "See everything before taking a plate."),
 P("Eggs first", "Scrambled, boiled or an omelet station."),
 P("Add fruit", "Berries or melon instead of juice."),
 S("26 g", "carbs in 1 cup of orange juice", "", US, "drink"),
 P("Pick one starch", "A slice of toast, small waffle or oatmeal."),
 S("19 g", "carbs in a plain 4-inch waffle", "Hotel waffles are often bigger.", FS, "bread"),
 T("At your next hotel buffet, *start with eggs*.", "Then add one starch."),
], "Send this to someone traveling for work.", "What do you grab at a hotel buffet?", ["travel", "breakfastideas"])

post("travel", "Cruise and all-inclusive", "On the go", [
 H("All-you-can-eat vacation? *Two rules* make it easier.", "", "plate"),
 P("Rule 1: one plate per round", "Fill one plate, sit down, enjoy it."),
 P("Rule 2: pick the best dessert", "Not one of everything."),
 P("Drinks add up", "Frozen drinks and mixers are often very sweet."),
 S("39 g", "carbs in a 12-ounce cola", "Mixers can match or beat this.", US, "drink"),
 P("Walk the ship or resort", "Take stairs and walk to meals."),
 P("Enjoy the food", "It's a vacation. Plan, don't stress."),
 T("On your next trip, try *one plate per round*.", "Then pick one dessert."),
], "Send this to your vacation buddy.", "Cruise or resort?", ["vacation", "travel"])

# ================================================================ CAREGIVERS
post("caregivers", "Cooking for a parent with diabetes", "For caregivers", [
 H("Cooking for a parent with diabetes? *Start here*.", "", "plate"),
 P("Use the plate method", "Half vegetables, one quarter protein, one quarter carbs."),
 P("Keep their favorites", "Adjust portions instead of banning dishes."),
 P("Soft foods work too", "Soups, stews, eggs and beans are easy to eat."),
 S("37 g", "carbs in 1 cup of cooked lentils", "Lentil soup is filling and soft.", FS, "bowl"),
 P("Ask about their medicines", "Meal timing can matter. Their care team can explain."),
 P("Include them", "Let them choose meals when they can."),
 T("Cook *one plate-method dinner* with your parent this week.", "Let them choose the vegetables."),
], "Send this to a sibling caring for a parent.", "What does your parent love to eat?", ["caregiver", "familysupport"])

post("caregivers", "Supporting a partner", "For caregivers", [
 H("Your partner has diabetes. *What actually helps*.", "", "plate"),
 P("Ask, don't assume", "Ask what kind of support they want."),
 P("Skip the food comments", "Comments on their plate rarely help."),
 P("Eat the same meals", "Many changes are good for both of you."),
 P("Keep the house stocked", "Fruit, vegetables and protein snacks in reach."),
 P("Join the walk", "A walk after dinner together."),
 LN("Be a *teammate*, not a referee.", ""),
 T("Ask your partner: *what would help most?*", "Then do that one thing."),
], "Send this to your partner.", "What support helps you most?", ["relationships", "diabetessupport"])

post("caregivers", "Packing a lunch for someone", "For caregivers", [
 H("Packing a lunch for someone with diabetes? *Use this box*.", "", "bowl"),
 P("Protein", "Chicken, tuna, eggs, tofu or beans."),
 P("Vegetables", "Cut peppers, cucumbers, carrots or a salad."),
 P("One carb", "A sandwich, a small wrap, crackers or fruit."),
 S("13 g", "carbs in 1 slice of bread", "A one-slice open sandwich keeps it light.", FS, "bread"),
 P("Water bottle", "Skip juice boxes."),
 P("Label it", "If they count carbs, a sticky note helps."),
 T("Pack *one lunch* using this box tomorrow.", "Protein, vegetables, one carb."),
], "Send this to someone who packs lunches.", "What is in your lunch box?", ["lunchideas", "caregiver"])

post("caregivers", "Caregiver burnout", "For caregivers", [
 H("Caring for someone else? *You need care too*.", "", "cup"),
 P("Your meals count", "Caregivers often skip their own meals."),
 P("Batch cook for both", "One pot of soup feeds two people for days."),
 P("Ask for help", "Let family take one meal a week."),
 P("Take short breaks", "Ten minutes outside helps."),
 P("Join a group", "Caregiver support groups exist online and locally."),
 LN("You can't pour from an *empty cup*.", ""),
 T("Ask someone to *cover one meal* this week.", "Use the time for yourself."),
], "Send this to a caregiver you know.", "Who helps you?", ["caregiver", "selfcare"])

from lib import *

# ================================================================ BASICS
post("basics", "What one carb choice looks like", "Carb basics", [
 H("One *carb choice* is 15 grams. Here is what that looks like.", "Real portions, not guesses.", "plate", "Save this"),
 S("15 g", "is one carb choice", "Many meal plans count carbs in these units.", CDC),
 S("1 slice", "of bread is about one carb choice", "A regular slice has about 13 g.", FS, "bread"),
 S("⅓ cup", "of cooked white rice is about one choice", "A full cup is about 45 g, or three choices.", US, "bowl"),
 S("1 small", "apple or orange is about one choice", "A medium orange has about 15 g.", FS, "orange"),
 S("1 cup", "of milk is close to one choice", "About 12 g of carbs.", MICH, "drink"),
 S("3 cups", "of air-popped popcorn is a little more", "About 19 g with nearly 4 g of fiber.", US, "bowl"),
 P("Why it helps", "Thinking in choices makes it easy to compare a plate at a glance."),
 T("At your next meal, count your plate in *carb choices*.", "One choice is about 15 g."),
], "Send this to someone learning to count carbs.", "Do you count in grams or carb choices?", ["carbcounting", "diabetesbasics"])

post("basics", "Rice, measured", "Portion check", [
 H("Most rice bowls hold *two to three cups*.", "Measure once and you will see it.", "bowl"),
 S("45 g", "carbs in 1 cup of cooked white rice", "", US, "bowl"),
 S("46 g", "carbs in 1 cup of cooked brown rice", "With 3.5 g of fiber instead of under 1 g.", US, "bowl"),
 S("39 g", "carbs in 1 cup of cooked quinoa", "With about 5 g of fiber.", US, "bowl"),
 P("Brown rice is not lower", "Brown and white rice are almost the same in carbs. The fiber is the difference."),
 P("Measure once", "Scoop rice into a measuring cup, then into your usual bowl. Note where it sits."),
 P("Half and half", "Mix half rice with cauliflower rice or vegetables to stretch the bowl."),
 T("Tonight, *measure your rice* before it hits the plate.", "Remember how the cup looks in your bowl."),
], "Send this to the rice lover in your family.", "How much rice is in your usual bowl?", ["carbcounting", "portioncontrol"])

post("basics", "Read the label in order", "Label school", [
 H("Read a nutrition label *in this order*.", "Six stops, top to bottom.", "label", "Save this"),
 L("serving", "1. Serving size first", "Every number below is for this amount. Compare it to what you eat."),
 L("carbs", "2. Total Carbohydrate", "This is the main number for carb counting. It includes sugars and fiber."),
 L("fiber", "3. Dietary Fiber", "More fiber per serving usually means a slower, fuller food."),
 L("added", "4. Added Sugars", "Sugar put in during processing. The Daily Value is 50 g."),
 L("sodium", "5. Sodium", "Worth a glance for heart health. Under 5% DV is low, over 20% is high."),
 L("protein", "6. Protein", "Protein with carbs makes a snack more filling."),
 T("Pick *one package* in your pantry and read it in this order.", "Start with the serving size."),
], "Send this to someone who skips the label.", "Which line do you check first?", ["nutritionlabel", "labelreading"])

post("basics", "Build the plate first", "Plate method", [
 H("No counting needed. *Start with a 9-inch plate*.", "The plate method, step by step.", "plate"),
 S("9 in", "is the plate size the method uses", "Many dinner plates are 11 or 12 inches.", ADA, "plate"),
 P("Half: non-starchy vegetables", "Salad, broccoli, green beans, peppers, carrots, mushrooms."),
 P("One quarter: lean protein", "Chicken, fish, eggs, tofu, beans or lean meat."),
 P("One quarter: carb foods", "Rice, pasta, potatoes, bread, corn, beans or fruit."),
 P("Water to drink", "Water or a zero-calorie drink keeps the plate the main event."),
 P("Use what you have", "If your plates are bigger, leave a border around the food."),
 T("Tonight, fill *half the plate* with vegetables first.", "Then add protein and carbs."),
], "Send this to whoever cooks dinner tonight.", "How close is your dinner plate to this?", ["platemethod", "diabetesbasics"])

post("basics", "Starchy vs non-starchy vegetables", "Carb basics", [
 H("Not every vegetable counts the *same*.", "Starchy and non-starchy, side by side.", "plate"),
 S("37 g", "carbs in 1 medium baked potato", "Potatoes count as a carb food.", US, "plate"),
 S("10 g", "carbs in ½ cup of green peas", "Peas and corn are starchy too.", FS),
 S("5 g", "is about the carbs in a serving of non-starchy vegetables", "1 cup raw or ½ cup cooked.", CDC, "plate"),
 LI("Non-starchy", "Broccoli", "Spinach and salad greens", "Green beans", "Peppers", "Cauliflower", "Mushrooms"),
 LI("Starchy", "Potatoes", "Corn", "Peas", "Winter squash", "Plantains", "Beans and lentils"),
 P("Place them on the plate", "Starchy vegetables go in the carb quarter. Non-starchy fill the half."),
 T("At dinner, put *starchy vegetables* in the carb quarter.", "Fill the half with non-starchy ones."),
], "Send this to someone confused about vegetables.", "Which non-starchy vegetable do you eat most?", ["vegetables", "diabetesbasics"])

post("basics", "Fiber, explained", "Carb basics", [
 H("Fiber is the carb that *works for you*.", "Where it hides and how much.", "berries"),
 S("15 g", "fiber in 1 cup of black beans", "", US, "bowl"),
 S("8 g", "fiber in 1 cup of raspberries", "", FS, "berries"),
 S("6 g", "fiber in 1 cup of whole wheat spaghetti", "White spaghetti has about 2.5 g.", FS, "bowl"),
 S("0.6 g", "fiber in 1 cup of white rice", "Brown rice has about 3.5 g.", US, "bowl"),
 P("Why it matters", "Fiber slows digestion, so a meal feels fuller and lasts longer."),
 L("fiber", "Find it on the label", "Dietary Fiber sits under Total Carbohydrate. Higher is usually better."),
 T("Add *one high-fiber food* to lunch today.", "Beans, berries or a whole grain."),
], "Send this to someone who wants to feel full longer.", "What is your favorite high-fiber food?", ["fiber", "diabetesbasics"])

post("basics", "Serving size is not a suggestion", "Label school", [
 H("The label serving is what people *actually eat*. Not what to eat.", "The FDA said so.", "label"),
 P("What the FDA says", "Serving sizes are based on what people usually eat, not a recommendation.", "label"),
 P("Ice cream changed", "The reference serving went from ½ cup to ⅔ cup."),
 P("Soda changed", "The reference amount went from 8 ounces to 12 ounces."),
 P("Yogurt changed", "The reference amount is now 6 ounces."),
 L("serving", "Compare to your portion", "If you eat double the serving, double every number."),
 S("2x", "is how many servings some bowls hold", "Measure once to know your own portion.", FDA),
 T("Measure *one portion* of a food you eat often.", "Compare it to the label serving."),
], "Send this to someone who trusts the serving size.", "Have you ever measured your cereal bowl?", ["nutritionlabel", "portioncontrol"])

post("basics", "Protein with carbs", "Carb basics", [
 H("Pair carbs with protein. *Here is why*.", "Simple pairings that work.", "plate"),
 P("Protein slows the plate", "A meal with protein and fiber tends to digest more slowly and keeps you full."),
 LI("Easy pairings", "Apple with peanut butter", "Crackers with cheese", "Toast with eggs", "Berries with yogurt", "Rice with chicken", "Tortilla with beans"),
 S("0 g", "carbs in 4 ounces of roast turkey", "Most plain meats and fish add protein, not carbs.", MD, "plate"),
 S("17 g", "carbs in 1 cup of plain low-fat yogurt", "With protein built in.", FS, "bowl"),
 P("Snacks too", "A carb snack alone often leaves you hungry sooner."),
 LN("Never a *lonely carb*.", "Give it a protein partner."),
 T("Add *protein* to your next snack.", "Cheese, nuts, yogurt or an egg."),
], "Send this to someone who snacks on crackers alone.", "What is your favorite protein pairing?", ["snackideas", "diabetesbasics"])

# ================================================================ SWAPS
post("swaps", "Juice or the whole fruit", "Smart swap", [
 H("A cup of orange juice vs *one whole orange*.", "Same fruit, different numbers.", "orange"),
 S("26 g", "carbs in 1 cup of orange juice", "With about 0.5 g of fiber.", US, "drink"),
 S("15 g", "carbs in 1 medium orange", "With about 3 g of fiber.", FS, "orange"),
 SW("Orange juice, 1 cup", "26 g carbs", "1 medium orange", "15 g carbs", "And six times the fiber.", US),
 P("Why fruit wins", "Chewing and fiber make whole fruit more filling than juice."),
 P("It takes several oranges", "One cup of juice takes the juice of about three oranges."),
 P("If you love juice", "Pour a small glass and drink it with a meal."),
 T("Tomorrow, eat *one orange* instead of a glass of juice.", "Drink water alongside."),
], "Send this to someone who drinks juice every morning.", "Juice or whole fruit at your breakfast?", ["smartswap", "fruit"])

post("swaps", "Bagel to toast", "Smart swap", [
 H("One bagel has the carbs of *four slices of bread*.", "Breakfast bread compared.", "bread"),
 S("57 g", "carbs in 1 toasted bagel", "", FS, "bread"),
 S("13 g", "carbs in 1 regular slice of bread", "", FS, "bread"),
 SW("1 bagel", "57 g carbs", "1 slice whole wheat toast", "13 g carbs", "Plus about 2 g of fiber.", FS),
 P("Or go half", "Half a bagel with eggs is about 29 g and still feels like a bagel morning."),
 P("Scoop it", "Some bakeries will scoop out the inside if you ask."),
 P("Add protein", "Eggs, smoked salmon or cottage cheese make the meal last."),
 T("Next bagel morning, try *half a bagel* with eggs.", "See how long it keeps you full."),
], "Send this to your bagel-loving friend.", "Bagel or toast in the morning?", ["smartswap", "breakfastideas"])

post("swaps", "Pasta swaps", "Smart swap", [
 H("Three easy *pasta swaps*, with the numbers.", "Keep pasta night.", "bowl"),
 S("43 g", "carbs in 1 cup of cooked spaghetti", "With about 2.5 g of fiber.", US, "bowl"),
 SW("1 cup spaghetti", "43 g carbs", "1 cup whole wheat spaghetti", "37 g carbs", "And about 6 g of fiber.", FS),
 SW("2 cups spaghetti", "86 g carbs", "1 cup pasta + 1 cup zucchini", "about 47 g", "Same big bowl.", US),
 S("39 g", "carbs in 1 cup of quinoa", "A grain bowl option with 5 g fiber.", US, "bowl"),
 P("Protein makes one cup enough", "Meatballs, chicken, shrimp or white beans in the sauce."),
 P("Watch jarred sauce", "Some sauces have added sugar. Check the Added Sugars line."),
 T("Next pasta night, mix *half pasta, half vegetables*.", "Keep the sauce you love."),
], "Send this to your pasta night partner.", "Which pasta swap would you try?", ["smartswap", "pasta"])

post("swaps", "Soda swaps", "Smart swap", [
 H("Five *soda swaps* that still feel fun to drink.", "Zero to low carbs.", "drink"),
 S("39 g", "carbs in a 12-ounce can of cola", "", US, "drink"),
 LI("Swap ideas", "Sparkling water with lime", "Diet or zero-sugar soda", "Unsweet iced tea with lemon", "Water with cucumber and mint", "Half soda, half sparkling water"),
 SW("Regular cola", "39 g carbs", "Sparkling water with citrus", "about 0 g", "Still fizzy and cold.", US),
 P("Taper if you need to", "Start with half and half, then move toward plain sparkling."),
 P("Check flavored waters", "Some flavored waters have sugar. Read Total Carbohydrate."),
 LN("Same fizz. *Fewer carbs*.", ""),
 T("Replace *one soda* this week with sparkling water.", "Add lime or berries."),
], "Send this to your soda buddy.", "Which swap would you try first?", ["smartswap", "drinks"])

post("swaps", "Chips and snack swaps", "Smart swap", [
 H("Swap the chip bag for these *snack bowls*.", "Same crunch, better numbers.", "bowl"),
 S("14 g", "carbs in 1 ounce of potato chips", "With about 1 g of fiber.", FS, "box"),
 S("19 g", "carbs in 3 cups of air-popped popcorn", "With nearly 4 g of fiber and a big bowl.", US, "bowl"),
 SW("1 oz potato chips", "14 g carbs", "Cucumber slices + 2 tbsp hummus", "about 9 g", "Crunch and protein.", FS),
 P("Nuts in small handfuls", "Almonds and peanuts are low in carbs. A small handful is about an ounce."),
 P("Cheese crisps", "Baked cheese gives crunch with almost no carbs."),
 P("Pour, don't graze", "Eating from a bowl instead of the bag makes portions clear."),
 T("Pour your next snack into a *small bowl*.", "Put the bag away."),
], "Send this to your snack drawer buddy.", "What is your go-to crunchy snack?", ["smartswap", "snackideas"])

post("swaps", "Yogurt swaps", "Smart swap", [
 H("Fruit yogurt can have *almost three times* the carbs of plain.", "Same cup size.", "bowl"),
 S("17 g", "carbs in 1 cup of plain low-fat yogurt", "", FS, "bowl"),
 S("34 g", "carbs in 1 cup of vanilla low-fat yogurt", "", FS, "bowl"),
 S("47 g", "carbs in 1 cup of fruit low-fat yogurt", "", FS, "bowl"),
 SW("Fruit yogurt, 1 cup", "47 g carbs", "Plain yogurt + ½ cup berries", "about 27 g", "You choose the fruit.", FS),
 L("added", "Check Added Sugars", "Plain yogurt has natural milk sugar. Flavored cups add more."),
 P("Add crunch", "A few nuts or seeds on top give texture without much sugar."),
 T("Buy *plain yogurt* this week and add your own fruit.", "Compare the labels in the store."),
], "Send this to your yogurt-for-breakfast friend.", "Plain or flavored yogurt?", ["smartswap", "breakfastideas"])

post("swaps", "Potato swaps", "Smart swap", [
 H("Love potatoes? *Size and type* change the numbers.", "Four ways to compare.", "plate"),
 S("63 g", "carbs in 1 large baked potato", "", US, "plate"),
 S("37 g", "carbs in 1 medium baked potato", "", US, "plate"),
 S("24 g", "carbs in 1 medium sweet potato", "", US, "plate"),
 SW("1 cup mashed potatoes", "36 g carbs", "Half potato, half cauliflower mash", "about 20 g", "Same creamy side.", MD),
 SW("Medium fries", "50 g carbs", "Small baked potato with skin", "about 30 g", "Keep the skin for fiber.", FS),
 P("Cool and reheat", "Leftover potatoes work well in salads with vegetables and protein."),
 T("Next mash night, try *half cauliflower* in the pot.", "See if anyone notices."),
], "Send this to the potato lover in your house.", "Mashed, baked or fries?", ["smartswap", "potatoes"])

post("swaps", "Sandwich bread swaps", "Smart swap", [
 H("Your sandwich bread choices, *by the numbers*.", "Same lunch, different base.", "bread"),
 S("26 g", "carbs in 2 slices of regular bread", "", FS, "bread"),
 S("33 g", "carbs in 1 white pita", "", FS, "bread"),
 S("22 g", "carbs in 2 six-inch corn tortillas", "", TAMU, "bread"),
 SW("2 slices of bread", "26 g carbs", "Lettuce wrap with the same filling", "about 2 g", "Crunchy and cool.", FS),
 SW("2 slices of bread", "26 g carbs", "1 slice, open-face", "13 g carbs", "Same toppings.", FS),
 P("Look for fiber", "Whole grain breads with 3 g or more fiber per slice fill you up more."),
 T("Try *one lunch* this week as a lettuce wrap.", "Keep your favorite filling."),
], "Send this to your lunch buddy.", "Bread, wrap or lettuce?", ["smartswap", "lunchideas"])

# ================================================================ MYTHS
post("myths", "Three food myths", "Myth vs fact", [
 H("Three food myths *people still believe*.", "And what is actually true.", "plate"),
 M("You can never eat sugar again.", "Small amounts of sweets can fit when you plan for them."),
 M("Fruit is off the table.", "Whole fruit brings fiber and nutrients. Portion is the key."),
 M("Brown rice has far fewer carbs.", "Brown and white rice are about the same. Brown has more fiber."),
 S("45 g", "white rice, 1 cup", "Brown rice is about 46 g.", US, "bowl"),
 S("27 g", "carbs in a medium banana", "About two carb choices.", FS, "apple"),
 P("The common thread", "Portion, fiber and pairing matter more than any single food."),
 T("Pick *one myth* you believed and share the fact.", "Someone you know needs it."),
], "Send this to the friend who still believes these.", "Which myth did you believe?", ["foodmyths", "diabetesbasics"])

post("myths", "Honey is not lighter", "Myth vs fact", [
 H("Honey, maple syrup or sugar: *which is lightest*?", "The numbers might surprise you.", "cup"),
 S("17 g", "carbs in 1 tablespoon of honey", "", US),
 S("13 g", "carbs in 1 tablespoon of maple syrup", "", FS),
 S("12.5 g", "carbs in 1 tablespoon of table sugar", "About 4 g per teaspoon.", US),
 M("Honey is a lighter sweetener.", "Honey has more carbs per tablespoon than table sugar."),
 M("Natural sweeteners don't count.", "Honey, agave and syrup all count as added sugar on labels."),
 P("What helps", "Use less of whichever you like best and measure it once."),
 T("Measure *one teaspoon* of your sweetener next time.", "Then decide if you need more."),
], "Send this to the honey-in-tea friend.", "Honey, syrup or sugar in your kitchen?", ["foodmyths", "sweeteners"])

post("myths", "Sugar-free label myths", "Myth vs fact", [
 H("Sugar free does not mean *carb free*.", "What the label words actually mean.", "label"),
 P("Sugar free", "Less than 0.5 g of sugars per serving. Carbs from flour and starch still count.", "label"),
 P("No added sugar", "No sugar was added during processing. The food can still have natural sugar."),
 P("Reduced sugar", "At least 25% less sugar than the regular version."),
 M("Sugar-free cookies are carb free.", "Flour is a carb. Check Total Carbohydrate, not just Sugars."),
 L("carbs", "Read Total Carbohydrate", "This line includes starch, sugar and fiber."),
 S("<0.5 g", "sugars per serving to be called sugar free", "", FDA),
 T("Flip over *one sugar-free product* and read Total Carbohydrate.", "Is it lower than you thought?"),
], "Send this to someone who buys sugar-free sweets.", "Have you been surprised by a sugar-free label?", ["foodmyths", "nutritionlabel"])

post("myths", "Fruit myths", "Myth vs fact", [
 H("Fruit myths that keep people *away from fruit*.", "The numbers say otherwise.", "berries"),
 M("All fruit is too sweet.", "Berries are among the lowest-carb fruits, with lots of fiber."),
 S("12 g", "carbs in 1 cup of strawberry halves", "With 3 g of fiber.", FS, "berries"),
 S("14 g", "carbs in 1 cup of blackberries", "With nearly 8 g of fiber.", FS, "berries"),
 S("35 g", "carbs in 1 mango", "A bigger portion, still fine shared.", FS),
 M("Dried fruit is the same as fresh.", "Drying shrinks the fruit, so a small handful holds many carbs."),
 P("Pair fruit with protein", "Fruit with yogurt, cheese or nuts makes a fuller snack."),
 T("Have *a cup of berries* as your next snack.", "Add a few nuts."),
], "Send this to someone who gave up fruit.", "What is your favorite fruit?", ["foodmyths", "fruit"])

post("myths", "Gluten free myth", "Myth vs fact", [
 H("Gluten free does not mean *lower carb*.", "Here is what is really in the bag.", "bread"),
 M("Gluten-free bread is lower in carbs.", "Many gluten-free breads use rice or potato starch and have as many carbs or more."),
 P("Who needs gluten free", "People with celiac disease or gluten sensitivity. For carbs, it changes little."),
 S("11 g", "carbs in 1 six-inch corn tortilla", "Naturally gluten free, still a carb food.", TAMU, "bread"),
 S("45 g", "carbs in 1 cup of white rice", "Gluten free, and still 45 g.", US, "bowl"),
 L("carbs", "Compare Total Carbohydrate", "Put two breads side by side and compare per slice."),
 P("Look at fiber too", "Fiber per slice tells you more than the gluten-free claim."),
 T("Compare *two breads* by Total Carbohydrate per slice.", "Ignore the front of the bag."),
], "Send this to your gluten-free curious friend.", "Have you tried gluten-free bread?", ["foodmyths", "nutritionlabel"])

post("myths", "Skipping breakfast myth", "Myth vs fact", [
 H("Skipping meals to save carbs *often backfires*.", "What tends to happen instead.", "plate"),
 M("Skipping breakfast saves carbs.", "Many people eat more later when they arrive at lunch very hungry."),
 M("Eating late is the only problem.", "Big portions at any time matter more than the clock."),
 P("Steady works for many people", "Regular meals make portions easier to judge."),
 LI("Quick breakfasts", "Eggs and toast", "Greek yogurt and berries", "Cottage cheese and fruit", "Peanut butter on whole grain toast", "Oatmeal with nuts"),
 S("28 g", "carbs in 1 cup of cooked oatmeal", "With about 4 g of fiber.", US, "bowl"),
 P("Ask your care team", "Meal timing can matter with some medicines. Your care team can tailor it."),
 T("Plan *tomorrow's breakfast* tonight.", "Pick one from the list."),
], "Send this to the breakfast skipper.", "Do you eat breakfast?", ["foodmyths", "breakfastideas"])

post("myths", "Diabetic foods aisle myth", "Myth vs fact", [
 H("The *diabetic-friendly* aisle is mostly marketing.", "Read the back, not the front.", "box"),
 M("Products labeled diabetic are the way to go.", "These labels are marketing. The nutrition facts tell the real story."),
 M("Sugar alcohols have no effect.", "Sugar alcohols still have some carbs and can upset the stomach in large amounts."),
 P("They often cost more", "Regular foods in measured portions often work just as well."),
 L("carbs", "Total Carbohydrate is the truth", "It counts sugar, starch, fiber and sugar alcohols."),
 L("serving", "Check the serving", "Small servings make numbers look low."),
 P("Compare with the regular one", "Put both packages side by side and compare per serving."),
 T("Next shop, compare a *diabetic* product with the regular one.", "Read both labels."),
], "Send this to someone who buys the special aisle.", "Have you tried diabetic-labeled snacks?", ["foodmyths", "groceryshopping"])

<!-- Gerado por scripts/gerar_docs.py. Nao edite a mao. -->

# Base de conhecimento da arquitetura LLM+RAG

Os 84 documentos da base (Seção 3.3.2 do TCC). A coluna Texto é o conteúdo inserido no *prompt* quando o documento é recuperado; a coluna Termos é usada na recuperação por TF-IDF.

Fonte: `data/base_conhecimento.json`, gerado por `construir_kb` em `src/tcc/arch_llm_rag.py`.

| Tipo | Nome | Texto | Termos de indexação |
|---|---|---|---|
| esquema | formato | The output is a single JSON object with the fields: action, object, person, source, destination, location, attribute, information. 'action' is required; the others are optional. Values in lower case, without articles, categories in the singular. Recipient of 'bring/give me' = 'me'. | format, output, json, fields, action, object, person, source, destination, location, attribute, information |
| esquema | regras | Fill a field only when the command states it. 'it' refers to the last object; 'them' to the last person. source = where from; destination = where to/to whom. Never invent a value outside the context. Reply with the JSON only. | rules, filling, it, them, source, destination |
| acao | go_to | ACTION go_to: Move to a room or location. Required fields: destination. Optional: -. | go_to, go, navigate, move, head, walk |
| acao | take | ACTION take: Pick up an object, optionally from a source location. Required fields: object. Optional: source. | take, take, get, grasp, fetch, pick up |
| acao | deliver | ACTION deliver: Deliver an object to a person or location; 'bring/give me X from Y' is deliver with destination me. Required fields: object, destination. Optional: source, location. | deliver, bring, give, deliver, hand |
| acao | find_object | ACTION find_object: Locate an object, optionally in a room. Required fields: object. Optional: location. | find_object, find, locate, look for, search |
| acao | find_person | ACTION find_person: Locate a person, optionally in a room. Required fields: person. Optional: location. | find_person, find, locate, look for, meet |
| acao | meet | ACTION meet: Meet a person, optionally at a location. Required fields: person. Optional: location. | meet, meet, greet |
| acao | greet | ACTION greet: Greet a person, optionally in a room. Required fields: person. Optional: location. | greet, greet, salute, say hello, introduce yourself |
| acao | follow | ACTION follow: Follow a person, with optional source/destination/location. Required fields: person. Optional: source, destination, location. | follow, follow, accompany |
| acao | guide | ACTION guide: Guide a person to a destination, with optional source. Required fields: person, destination. Optional: source. | guide, guide, escort, lead, take |
| acao | count_objects | ACTION count_objects: Count the objects of a category at a location. Required fields: object, location. Optional: -. | count_objects, how many, count |
| acao | count_people | ACTION count_people: Count the people in a room, by pose/gesture or clothing. Required fields: location. Optional: person, attribute. | count_people, how many, count, wearing |
| acao | tell_person_info | ACTION tell_person_info: Tell a piece of information (name, pose, gesture) about a person. Required fields: information. Optional: location, source, destination. | tell_person_info, tell, name, pose, gesture |
| acao | tell_object_property | ACTION tell_object_property: Tell a property (biggest, smallest...) of an object/category at a location. Required fields: attribute, location. Optional: object. | tell_object_property, tell, what is, biggest, smallest, heaviest |
| acao | talk_info | ACTION talk_info: Say a topic to a person. Required fields: information. Optional: person, location. | talk_info, tell, say, talk |
| objeto | juice pack | object juice pack (category drink). Others in the category: cola, milk, orange juice, tropical juice, red wine, iced tea. | juice pack, drink, drinks |
| objeto | cola | object cola (category drink). Others in the category: juice pack, milk, orange juice, tropical juice, red wine, iced tea. | cola, drink, drinks |
| objeto | milk | object milk (category drink). Others in the category: juice pack, cola, orange juice, tropical juice, red wine, iced tea. | milk, drink, drinks |
| objeto | orange juice | object orange juice (category drink). Others in the category: juice pack, cola, milk, tropical juice, red wine, iced tea. | orange juice, drink, drinks |
| objeto | tropical juice | object tropical juice (category drink). Others in the category: juice pack, cola, milk, orange juice, red wine, iced tea. | tropical juice, drink, drinks |
| objeto | red wine | object red wine (category drink). Others in the category: juice pack, cola, milk, orange juice, tropical juice, iced tea. | red wine, drink, drinks |
| objeto | iced tea | object iced tea (category drink). Others in the category: juice pack, cola, milk, orange juice, tropical juice, red wine. | iced tea, drink, drinks |
| objeto | tennis ball | object tennis ball (category toy). Others in the category: rubiks cube, baseball, soccer ball, dice. | tennis ball, toy, toys |
| objeto | rubiks cube | object rubiks cube (category toy). Others in the category: tennis ball, baseball, soccer ball, dice. | rubiks cube, toy, toys |
| objeto | baseball | object baseball (category toy). Others in the category: tennis ball, rubiks cube, soccer ball, dice. | baseball, toy, toys |
| objeto | soccer ball | object soccer ball (category toy). Others in the category: tennis ball, rubiks cube, baseball, dice. | soccer ball, toy, toys |
| objeto | dice | object dice (category toy). Others in the category: tennis ball, rubiks cube, baseball, soccer ball. | dice, toy, toys |
| objeto | orange | object orange (category fruit). Others in the category: pear, peach, strawberry, apple, lemon, banana. | orange, fruit, fruits |
| objeto | pear | object pear (category fruit). Others in the category: orange, peach, strawberry, apple, lemon, banana. | pear, fruit, fruits |
| objeto | peach | object peach (category fruit). Others in the category: orange, pear, strawberry, apple, lemon, banana. | peach, fruit, fruits |
| objeto | strawberry | object strawberry (category fruit). Others in the category: orange, pear, peach, apple, lemon, banana. | strawberry, fruit, fruits |
| objeto | apple | object apple (category fruit). Others in the category: orange, pear, peach, strawberry, lemon, banana. | apple, fruit, fruits |
| objeto | lemon | object lemon (category fruit). Others in the category: orange, pear, peach, strawberry, apple, banana. | lemon, fruit, fruits |
| objeto | banana | object banana (category fruit). Others in the category: orange, pear, peach, strawberry, apple, lemon. | banana, fruit, fruits |
| objeto | plum | object plum (category fruit). Others in the category: orange, pear, peach, strawberry, apple, lemon. | plum, fruit, fruits |
| objeto | cornflakes | object cornflakes (category snack). Others in the category: pringles, cheezit. | cornflakes, snack, snacks |
| objeto | pringles | object pringles (category snack). Others in the category: cornflakes, cheezit. | pringles, snack, snacks |
| objeto | cheezit | object cheezit (category snack). Others in the category: cornflakes, pringles. | cheezit, snack, snacks |
| objeto | cup | object cup (category dish). Others in the category: bowl, fork, plate, knife, spoon. | cup, dish, dishes |
| objeto | bowl | object bowl (category dish). Others in the category: cup, fork, plate, knife, spoon. | bowl, dish, dishes |
| objeto | fork | object fork (category dish). Others in the category: cup, bowl, plate, knife, spoon. | fork, dish, dishes |
| objeto | plate | object plate (category dish). Others in the category: cup, bowl, fork, knife, spoon. | plate, dish, dishes |
| objeto | knife | object knife (category dish). Others in the category: cup, bowl, fork, plate, spoon. | knife, dish, dishes |
| objeto | spoon | object spoon (category dish). Others in the category: cup, bowl, fork, plate, knife. | spoon, dish, dishes |
| objeto | chocolate jello | object chocolate jello (category food). Others in the category: coffee grounds, mustard, tomato soup, tuna, strawberry jello, spam. | chocolate jello, food, food |
| objeto | coffee grounds | object coffee grounds (category food). Others in the category: chocolate jello, mustard, tomato soup, tuna, strawberry jello, spam. | coffee grounds, food, food |
| objeto | mustard | object mustard (category food). Others in the category: chocolate jello, coffee grounds, tomato soup, tuna, strawberry jello, spam. | mustard, food, food |
| objeto | tomato soup | object tomato soup (category food). Others in the category: chocolate jello, coffee grounds, mustard, tuna, strawberry jello, spam. | tomato soup, food, food |
| objeto | tuna | object tuna (category food). Others in the category: chocolate jello, coffee grounds, mustard, tomato soup, strawberry jello, spam. | tuna, food, food |
| objeto | strawberry jello | object strawberry jello (category food). Others in the category: chocolate jello, coffee grounds, mustard, tomato soup, tuna, spam. | strawberry jello, food, food |
| objeto | spam | object spam (category food). Others in the category: chocolate jello, coffee grounds, mustard, tomato soup, tuna, strawberry jello. | spam, food, food |
| objeto | sugar | object sugar (category food). Others in the category: chocolate jello, coffee grounds, mustard, tomato soup, tuna, strawberry jello. | sugar, food, food |
| objeto | cleanser | object cleanser (category cleaning supply). Others in the category: sponge. | cleanser, cleaning supply, cleaning supplies |
| objeto | sponge | object sponge (category cleaning supply). Others in the category: cleanser. | sponge, cleaning supply, cleaning supplies |
| categoria | drink | category drink (plural drinks). Use the singular. Members: juice pack, cola, milk, orange juice, tropical juice, red wine, iced tea. | drink, drinks |
| categoria | toy | category toy (plural toys). Use the singular. Members: tennis ball, rubiks cube, baseball, soccer ball, dice. | toy, toys |
| categoria | fruit | category fruit (plural fruits). Use the singular. Members: orange, pear, peach, strawberry, apple, lemon, banana, plum. | fruit, fruits |
| categoria | snack | category snack (plural snacks). Use the singular. Members: cornflakes, pringles, cheezit. | snack, snacks |
| categoria | dish | category dish (plural dishes). Use the singular. Members: cup, bowl, fork, plate, knife, spoon. | dish, dishes |
| categoria | food | category food (plural food). Use the singular. Members: chocolate jello, coffee grounds, mustard, tomato soup, tuna, strawberry jello, spam, sugar. | food, food |
| categoria | cleaning supply | category cleaning supply (plural cleaning supplies). Use the singular. Members: cleanser, sponge. | cleaning supply, cleaning supplies |
| comodo | bedroom | room bedroom. | bedroom |
| comodo | kitchen | room kitchen. | kitchen |
| comodo | office | room office. | office |
| comodo | living room | room living room. | living room |
| comodo | bathroom | room bathroom. | bathroom |
| local | bed | location bed (placement (where objects are put down)). | bed |
| local | shelf | location shelf (placement (where objects are put down)). | shelf |
| local | trashbin | location trashbin (navigation). | trashbin |
| local | potted plant | location potted plant (navigation). | potted plant |
| local | chairs | location chairs (navigation). | chairs |
| local | refrigerator | location refrigerator (placement (where objects are put down)). | refrigerator |
| local | cabinet | location cabinet (placement (where objects are put down)). | cabinet |
| local | coatrack | location coatrack (navigation). | coatrack |
| local | armchair | location armchair (navigation). | armchair |
| local | waste basket | location waste basket (navigation). | waste basket |
| local | storage rack | location storage rack (placement (where objects are put down)). | storage rack |
| local | side tables | location side tables (placement (where objects are put down)). | side tables |
| local | sofa | location sofa (placement (where objects are put down)). | sofa |
| local | entrance | location entrance (navigation). | entrance |
| pessoa | nomes | person names: Adel, Angel, Axel, Charlie, Jane, Jules, Morgan, Paris, Robin, Simone. Special value 'me' = the author of the command. | Adel, Angel, Axel, Charlie, Jane, Jules, Morgan, Paris, Robin, Simone, person, me |
| pessoa | descricoes | person by pose/gesture: waving person, person raising their left arm, person raising their right arm, person pointing to the left, person pointing to the right, sitting person, standing person, lying person. | person, waving, pointing, raising, sitting, standing, lying |
| pessoa | vestuario | person by clothing: 'person wearing <color> <garment>' (colors: blue, yellow, black, white, red, orange, gray; garments: t shirt, shirt, blouse, sweater, coat, jacket). | person, wearing, blue, yellow, black, white, red, orange, gray, t shirt, shirt, blouse, sweater, coat, jacket |

<!-- Gerado por scripts/gerar_docs.py. Nao edite a mao. -->

# Comandos canônicos e paráfrases

Os 100 comandos de C_original, a paráfrase de cada um em C_paráfrase, o nível de distância da paráfrase (Seção 3.2.4 do TCC) e o gabarito, que é o mesmo para o comando e a sua paráfrase.

Fontes: `data/comandos_original.jsonl` e `data/comandos_parafrase.jsonl`.

| Nº | Nível | Ação | Comando canônico | Paráfrase | Gabarito |
|---:|---:|---|---|---|---|
| 1 | 2 | `go_to` | navigate to the bed | walk over to the bed | `{"acao": "go_to", "destino": "bed"}` |
| 2 | 2 | `take` | take a peach from the shelf | grab a peach off the shelf | `{"acao": "take", "objeto": "peach", "origem": "shelf"}` |
| 3 | 4 | `find_person` | find a person pointing to the right in the living room | I need you to locate a person pointing to the right in the living room. | `{"acao": "find_person", "pessoa": "person pointing to right", "local": "living room"}` |
| 4 | 2 | `find_object` | find a red wine in the kitchen | locate a red wine inside the kitchen | `{"acao": "find_object", "objeto": "red wine", "local": "kitchen"}` |
| 5 | 1 | `meet` | meet Robin in the bathroom | get to know Robin in the bathroom | `{"acao": "meet", "pessoa": "robin", "local": "bathroom"}` |
| 6 | 1 | `count_objects` | tell me how many dishes there are on the shelf | count how many dishes there are on the shelf | `{"acao": "count_objects", "objeto": "dish", "local": "shelf"}` |
| 7 | 3 | `count_people` | tell me how many sitting persons are in the living room | In the living room, count the sitting persons. | `{"acao": "count_people", "pessoa": "sitting person", "local": "living room"}` |
| 8 | 3 | `tell_person_info` | tell me the gesture of the person at the sofa | At the sofa, report the gesture of the person. | `{"acao": "tell_person_info", "local": "sofa", "informacao": "gesture"}` |
| 9 | 1 | `tell_object_property` | tell me what is the biggest object on the sofa | let me know what is the biggest object on the sofa | `{"acao": "tell_object_property", "local": "sofa", "atributo": "biggest"}` |
| 10 | 3 | `talk_info` | say what day is today to the person pointing to the left in the office | In the office, tell what day is today to the person pointing to the left. | `{"acao": "talk_info", "pessoa": "person pointing to left", "local": "office", "informacao": "what day is today"}` |
| 11 | 2 | `follow` | follow Axel from the potted plant to the office | go after Axel from the potted plant to the office now | `{"acao": "follow", "pessoa": "axel", "origem": "potted plant", "destino": "office"}` |
| 12 | 5 | `guide` | take Angel from the cabinet to the refrigerator | When you're ready, escort Angel from the cabinet to the refrigerator. | `{"acao": "guide", "pessoa": "angel", "origem": "cabinet", "destino": "refrigerator"}` |
| 13 | 1 | `guide` | guide the sitting person from the side tables to the bathroom | escort the sitting person from the side tables to the bathroom | `{"acao": "guide", "pessoa": "sitting person", "origem": "side tables", "destino": "bathroom"}` |
| 14 | 2 | `guide` | take the person wearing a red t shirt from the shelf to the bathroom | escort the person wearing a red t shirt from the shelf over to the bathroom | `{"acao": "guide", "pessoa": "person wearing red t shirt", "origem": "shelf", "destino": "bathroom"}` |
| 15 | 1 | `deliver` | bring me a sugar from the shelf | hand me a sugar from the shelf | `{"acao": "deliver", "objeto": "sugar", "origem": "shelf", "destino": "me"}` |
| 16 | 2 | `tell_object_property` | tell me what is the biggest food on the shelf | let me know which is the biggest food on the shelf | `{"acao": "tell_object_property", "objeto": "food", "local": "shelf", "atributo": "biggest"}` |
| 17 | 5 | `greet` | salute the person wearing a white t shirt in the bedroom | When you have a moment, say hi to the person wearing a white t shirt in the bedroom. | `{"acao": "greet", "pessoa": "person wearing white t shirt", "local": "bedroom"}` |
| 18 | 1 | `greet` | say hello to Angel in the living room | greet Angel in the living room | `{"acao": "greet", "pessoa": "angel", "local": "living room"}` |
| 19 | 2 | `meet` | meet Paris at the storage rack | get to know Paris by the storage rack | `{"acao": "meet", "pessoa": "paris", "local": "storage rack"}` |
| 20 | 4 | `count_people` | tell me how many people in the kitchen are wearing white jackets | I need you to count for me how many people in the kitchen are wearing white jackets. | `{"acao": "count_people", "local": "kitchen", "atributo": "white jackets"}` |
| 21 | 4 | `tell_person_info` | tell the pose of the person at the potted plant to the person at the storage rack | I need you to report the pose of the person at the potted plant to the person at the storage rack. | `{"acao": "tell_person_info", "origem": "potted plant", "destino": "storage rack", "informacao": "pose"}` |
| 22 | 3 | `follow` | follow the lying person in the bathroom | In the bathroom, go after the lying person. | `{"acao": "follow", "pessoa": "lying person", "local": "bathroom"}` |
| 23 | 4 | `talk_info` | say what day is tomorrow to the person raising their left arm in the living room | Your task is to tell the person raising their left arm in the living room what day is tomorrow. | `{"acao": "talk_info", "pessoa": "person raising their left arm", "local": "living room", "informacao": "what day is tomorrow"}` |
| 24 | 3 | `tell_object_property` | tell me what is the thinnest dish on the shelf | On the shelf, report the thinnest dish. | `{"acao": "tell_object_property", "objeto": "dish", "local": "shelf", "atributo": "thinnest"}` |
| 25 | 2 | `greet` | greet Adel in the kitchen | say hello to Adel in the kitchen right away | `{"acao": "greet", "pessoa": "adel", "local": "kitchen"}` |
| 26 | 3 | `meet` | meet Angel in the kitchen | In the kitchen, get to know Angel. | `{"acao": "meet", "pessoa": "angel", "local": "kitchen"}` |
| 27 | 3 | `take` | get a toy from the refrigerator | From the refrigerator, grab a toy. | `{"acao": "take", "objeto": "toy", "origem": "refrigerator"}` |
| 28 | 3 | `find_object` | locate a food in the bathroom | In the bathroom, look for a food. | `{"acao": "find_object", "objeto": "food", "local": "bathroom"}` |
| 29 | 4 | `meet` | meet Charlie in the kitchen | You should get acquainted with Charlie in the kitchen. | `{"acao": "meet", "pessoa": "charlie", "local": "kitchen"}` |
| 30 | 3 | `go_to` | go to the trashbin | Head to the trashbin. | `{"acao": "go_to", "destino": "trashbin"}` |
| 31 | 5 | `meet` | meet Angel in the living room | When you're free, get to know Angel in the living room. | `{"acao": "meet", "pessoa": "angel", "local": "living room"}` |
| 32 | 5 | `tell_person_info` | tell me the pose of the person in the bedroom | When you have a moment, let me know the pose of the person in the bedroom. | `{"acao": "tell_person_info", "local": "bedroom", "informacao": "pose"}` |
| 33 | 5 | `talk_info` | say your teams name to the person raising their right arm in the bedroom | When you're ready, tell the person raising their right arm in the bedroom your teams name. | `{"acao": "talk_info", "pessoa": "person raising their right arm", "local": "bedroom", "informacao": "your teams name"}` |
| 34 | 4 | `take` | get a dish from the sofa | I need you to grab a dish from the sofa. | `{"acao": "take", "objeto": "dish", "origem": "sofa"}` |
| 35 | 4 | `go_to` | go to the bathroom | Your task is to head to the bathroom. | `{"acao": "go_to", "destino": "bathroom"}` |
| 36 | 4 | `tell_object_property` | tell me what is the lightest object on the sofa | I need you to let me know what the lightest object on the sofa is. | `{"acao": "tell_object_property", "local": "sofa", "atributo": "lightest"}` |
| 37 | 1 | `meet` | meet Simone at the refrigerator | get acquainted with Simone at the refrigerator | `{"acao": "meet", "pessoa": "simone", "local": "refrigerator"}` |
| 38 | 5 | `tell_object_property` | tell me what is the smallest toy on the bed | When you have a moment, let me know the smallest toy on the bed. | `{"acao": "tell_object_property", "objeto": "toy", "local": "bed", "atributo": "smallest"}` |
| 39 | 4 | `find_object` | find a red wine in the living room | You should locate a red wine in the living room. | `{"acao": "find_object", "objeto": "red wine", "local": "living room"}` |
| 40 | 1 | `talk_info` | tell what day is today to the person raising their left arm in the living room | say what day is today to the person raising their left arm in the living room | `{"acao": "talk_info", "pessoa": "person raising their left arm", "local": "living room", "informacao": "what day is today"}` |
| 41 | 2 | `deliver` | bring me a knife from the shelf | give me a knife off the shelf now | `{"acao": "deliver", "objeto": "knife", "origem": "shelf", "destino": "me"}` |
| 42 | 2 | `meet` | meet Jules in the living room | get to know Jules inside the living room right away | `{"acao": "meet", "pessoa": "jules", "local": "living room"}` |
| 43 | 5 | `go_to` | go to the bedroom | When you're ready, head over to the bedroom. | `{"acao": "go_to", "destino": "bedroom"}` |
| 44 | 1 | `go_to` | go to the potted plant | head to the potted plant | `{"acao": "go_to", "destino": "potted plant"}` |
| 45 | 3 | `greet` | salute Angel in the bathroom | In the bathroom, greet Angel. | `{"acao": "greet", "pessoa": "angel", "local": "bathroom"}` |
| 46 | 5 | `take` | fetch a sugar from the storage rack | When you get a chance, grab a sugar from the storage rack. | `{"acao": "take", "objeto": "sugar", "origem": "storage rack"}` |
| 47 | 1 | `take` | take a toy from the bed | grab a toy from the bed | `{"acao": "take", "objeto": "toy", "origem": "bed"}` |
| 48 | 3 | `meet` | meet Morgan in the living room | In the living room, get acquainted with Morgan. | `{"acao": "meet", "pessoa": "morgan", "local": "living room"}` |
| 49 | 4 | `follow` | follow the waving person at the side tables | I need you to go after the waving person at the side tables. | `{"acao": "follow", "pessoa": "waving person", "local": "side tables"}` |
| 50 | 3 | `deliver` | bring me a strawberry from the shelf | From the shelf, hand me a strawberry. | `{"acao": "deliver", "objeto": "strawberry", "origem": "shelf", "destino": "me"}` |
| 51 | 2 | `go_to` | navigate to the chairs | walk over to the chairs | `{"acao": "go_to", "destino": "chairs"}` |
| 52 | 1 | `tell_object_property` | tell me what is the heaviest cleaning supply on the sofa | let me know what is the heaviest cleaning supply on the sofa | `{"acao": "tell_object_property", "objeto": "cleaning supply", "local": "sofa", "atributo": "heaviest"}` |
| 53 | 3 | `go_to` | go to the shelf | Proceed to the shelf. | `{"acao": "go_to", "destino": "shelf"}` |
| 54 | 2 | `take` | get a fork from the bed | grab a fork off the bed | `{"acao": "take", "objeto": "fork", "origem": "bed"}` |
| 55 | 2 | `tell_object_property` | tell me what is the smallest cleaning supply on the sofa | let me know which is the smallest cleaning supply on the sofa | `{"acao": "tell_object_property", "objeto": "cleaning supply", "local": "sofa", "atributo": "smallest"}` |
| 56 | 3 | `take` | grasp a toy from the shelf | From the shelf, pick up a toy. | `{"acao": "take", "objeto": "toy", "origem": "shelf"}` |
| 57 | 4 | `go_to` | navigate to the side tables | Your task is to proceed to the side tables. | `{"acao": "go_to", "destino": "side tables"}` |
| 58 | 5 | `find_object` | find an orange juice in the bathroom | Whenever you're free, look for an orange juice in the bathroom. | `{"acao": "find_object", "objeto": "orange juice", "local": "bathroom"}` |
| 59 | 5 | `go_to` | go to the storage rack | When you're ready, head to the storage rack. | `{"acao": "go_to", "destino": "storage rack"}` |
| 60 | 3 | `tell_object_property` | tell me what is the lightest toy on the storage rack | On the storage rack, report the lightest toy. | `{"acao": "tell_object_property", "objeto": "toy", "local": "storage rack", "atributo": "lightest"}` |
| 61 | 2 | `talk_info` | say your teams affiliation to the person pointing to the right in the bathroom | tell your teams affiliation to the person pointing to the right inside the bathroom | `{"acao": "talk_info", "pessoa": "person pointing to right", "local": "bathroom", "informacao": "your teams affiliation"}` |
| 62 | 1 | `go_to` | navigate to the kitchen | go to the kitchen | `{"acao": "go_to", "destino": "kitchen"}` |
| 63 | 2 | `count_objects` | tell me how many fruits there are on the cabinet | count the fruits that are on the cabinet right away | `{"acao": "count_objects", "objeto": "fruit", "local": "cabinet"}` |
| 64 | 4 | `tell_object_property` | tell me what is the biggest object on the bed | You should let me know what the biggest object on the bed is. | `{"acao": "tell_object_property", "local": "bed", "atributo": "biggest"}` |
| 65 | 5 | `tell_object_property` | tell me what is the biggest drink on the storage rack | When you have a moment, let me know what the biggest drink on the storage rack is. | `{"acao": "tell_object_property", "objeto": "drink", "local": "storage rack", "atributo": "biggest"}` |
| 66 | 3 | `talk_info` | tell the time to the person raising their left arm in the office | In the office, say the time to the person raising their left arm. | `{"acao": "talk_info", "pessoa": "person raising their left arm", "local": "office", "informacao": "time"}` |
| 67 | 3 | `guide` | escort the person wearing a yellow sweater from the chairs to the bathroom | From the chairs, lead the person wearing a yellow sweater to the bathroom. | `{"acao": "guide", "pessoa": "person wearing yellow sweater", "origem": "chairs", "destino": "bathroom"}` |
| 68 | 2 | `go_to` | navigate to the bathroom | head to the bathroom now | `{"acao": "go_to", "destino": "bathroom"}` |
| 69 | 4 | `deliver` | give me an orange juice from the bed | I need you to hand me an orange juice from the bed. | `{"acao": "deliver", "objeto": "orange juice", "origem": "bed", "destino": "me"}` |
| 70 | 4 | `take` | take a dish from the bed | You should pick up a dish from the bed. | `{"acao": "take", "objeto": "dish", "origem": "bed"}` |
| 71 | 5 | `deliver` | bring me a baseball from the storage rack | When you're ready, hand me a baseball from the storage rack. | `{"acao": "deliver", "objeto": "baseball", "origem": "storage rack", "destino": "me"}` |
| 72 | 4 | `talk_info` | tell what day is today to the person pointing to the left in the kitchen | Your task is to inform the person pointing to the left in the kitchen what day is today. | `{"acao": "talk_info", "pessoa": "person pointing to left", "local": "kitchen", "informacao": "what day is today"}` |
| 73 | 1 | `deliver` | bring me a milk from the refrigerator | give me a milk from the refrigerator | `{"acao": "deliver", "objeto": "milk", "origem": "refrigerator", "destino": "me"}` |
| 74 | 5 | `follow` | follow Jules from the sofa to the bathroom | When you're ready, go after Jules from the sofa to the bathroom. | `{"acao": "follow", "pessoa": "jules", "origem": "sofa", "destino": "bathroom"}` |
| 75 | 4 | `guide` | escort the person wearing a black sweater from the entrance to the sofa | I need you to guide the person wearing a black sweater from the entrance to the sofa. | `{"acao": "guide", "pessoa": "person wearing black sweater", "origem": "entrance", "destino": "sofa"}` |
| 76 | 3 | `go_to` | go to the living room | Navigate to the living room. | `{"acao": "go_to", "destino": "living room"}` |
| 77 | 1 | `tell_object_property` | tell me what is the biggest object on the cabinet | let me know what is the biggest object on the cabinet | `{"acao": "tell_object_property", "local": "cabinet", "atributo": "biggest"}` |
| 78 | 4 | `greet` | introduce yourself to Charlie in the kitchen | You should greet Charlie in the kitchen. | `{"acao": "greet", "pessoa": "charlie", "local": "kitchen"}` |
| 79 | 2 | `tell_object_property` | tell me what is the largest object on the shelf | let me know which is the largest object on the shelf | `{"acao": "tell_object_property", "local": "shelf", "atributo": "largest"}` |
| 80 | 4 | `go_to` | go to the office | I need you to walk to the office. | `{"acao": "go_to", "destino": "office"}` |
| 81 | 5 | `find_person` | locate a lying person in the bathroom | When you have a moment, search for a lying person in the bathroom. | `{"acao": "find_person", "pessoa": "lying person", "local": "bathroom"}` |
| 82 | 1 | `find_object` | locate a food in the office | find a food in the office | `{"acao": "find_object", "objeto": "food", "local": "office"}` |
| 83 | 5 | `talk_info` | say your teams affiliation to the person pointing to the right in the kitchen | When you're ready, tell the person pointing to the right in the kitchen your teams affiliation. | `{"acao": "talk_info", "pessoa": "person pointing to right", "local": "kitchen", "informacao": "your teams affiliation"}` |
| 84 | 5 | `take` | take a cup from the cabinet | When you get a chance, grab a cup from the cabinet. | `{"acao": "take", "objeto": "cup", "origem": "cabinet"}` |
| 85 | 5 | `count_people` | tell me how many people in the bathroom are wearing white blouses | When you're ready, tell me how many people are wearing white blouses in the bathroom. | `{"acao": "count_people", "local": "bathroom", "atributo": "white blouses"}` |
| 86 | 4 | `meet` | meet Jane in the bathroom | Your task is to get to know Jane in the bathroom. | `{"acao": "meet", "pessoa": "jane", "local": "bathroom"}` |
| 87 | 2 | `find_object` | look for a food in the kitchen | search for a food inside the kitchen | `{"acao": "find_object", "objeto": "food", "local": "kitchen"}` |
| 88 | 5 | `meet` | meet Adel in the office | When you're free, get acquainted with Adel in the office. | `{"acao": "meet", "pessoa": "adel", "local": "office"}` |
| 89 | 3 | `tell_object_property` | tell me what is the lightest object on the side tables | On the side tables, report the lightest object. | `{"acao": "tell_object_property", "local": "side tables", "atributo": "lightest"}` |
| 90 | 1 | `take` | get a tomato soup from the cabinet | fetch a tomato soup from the cabinet | `{"acao": "take", "objeto": "tomato soup", "origem": "cabinet"}` |
| 91 | 1 | `find_person` | look for a sitting person in the kitchen | search for a sitting person in the kitchen | `{"acao": "find_person", "pessoa": "sitting person", "local": "kitchen"}` |
| 92 | 4 | `tell_object_property` | tell me what is the largest object on the bed | You should let me know what the largest object on the bed is. | `{"acao": "tell_object_property", "local": "bed", "atributo": "largest"}` |
| 93 | 5 | `tell_object_property` | tell me what is the lightest cleaning supply on the sofa | When you have a moment, let me know the lightest cleaning supply on the sofa. | `{"acao": "tell_object_property", "objeto": "cleaning supply", "local": "sofa", "atributo": "lightest"}` |
| 94 | 2 | `take` | fetch a bowl from the cabinet | pick up a bowl off the cabinet | `{"acao": "take", "objeto": "bowl", "origem": "cabinet"}` |
| 95 | 3 | `find_object` | find an iced tea in the living room | In the living room, locate an iced tea. | `{"acao": "find_object", "objeto": "iced tea", "local": "living room"}` |
| 96 | 1 | `tell_object_property` | tell me what is the lightest snack on the bed | let me know what is the lightest snack on the bed | `{"acao": "tell_object_property", "objeto": "snack", "local": "bed", "atributo": "lightest"}` |
| 97 | 1 | `meet` | meet Angel at the coatrack | get to know Angel at the coatrack | `{"acao": "meet", "pessoa": "angel", "local": "coatrack"}` |
| 98 | 1 | `follow` | follow Robin from the waste basket to the office | go after Robin from the waste basket to the office | `{"acao": "follow", "pessoa": "robin", "origem": "waste basket", "destino": "office"}` |
| 99 | 5 | `guide` | lead the lying person from the coatrack to the side tables | When you're ready, escort the lying person from the coatrack to the side tables. | `{"acao": "guide", "pessoa": "lying person", "origem": "coatrack", "destino": "side tables"}` |
| 100 | 2 | `tell_object_property` | tell me what is the thinnest object on the refrigerator | let me know which is the thinnest object on the refrigerator | `{"acao": "tell_object_property", "local": "refrigerator", "atributo": "thinnest"}` |

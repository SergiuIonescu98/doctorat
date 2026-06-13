import ollama
import re


## dati mi un element emotie propozitie orice
## ce locatie va inspira asta ?  ( dar poate nu mi inspira obligatoriu o locatie geografica )
## si daca ne gandim la munte unde suntem ?
##

## poate emotia asta imi inspira un obiect nu o locatie si de la obiectul ala sa ajung la o locatie
## ideea ca sunt mai multe cai de a ajunge la acel rezultat. si llm-ul trebuie sa mi ofere asta !

## practic trebuie sa fie ceva mai fine grained nu neaparat sa se ajunga brusc
## faci x y z. E un proces pana se ajunge la locatie si cum arata ea. 
## Se pot naste mai multe intrebari
## intre timp


## mai e o problema in general cand spunem ceva folosim si intonatie emotie
## de multe nu ne inspira doar cuvantul dar si cum il spunem.

### si e mai ok asa. Ai spre ex joy --> si iti da dancing. E bine ca asta m-ar duce la Dancing Trees poate :)) on a mountain
### so it should be more divergent. Eco sistemul e doar o locatie definita cat mai detaliat. Sa nu fie o ordine anume

### create the knowledge graph for the personna during run time, for fine tuning !
### deci doar asa lora si prompt engineer -> story -> create character -> deploy knowldege graph -> pipecat speak

################################################
MODEL_NAME = "story_designer"

FROM_GEMMA = 'gemma3'
FROM_LLAMA = 'llama3.2:latest'

TEMPERATURE = 0.4
SYSTEM = "You are a precise and creative world-building assistant"
##############################################

ollama.create(
              model=MODEL_NAME, 
              from_=FROM_GEMMA, 
              parameters= {
                  "temperature" : TEMPERATURE
              },
              system=SYSTEM
              )

def ask(model, prompt):
    print("Thinking...")
    res = ollama.generate(model=model, prompt=prompt)
    return res["response"].strip()

def split_paragprahs(input_text):
    paragraphs = re.split(r'\n?\d+\.\s+', input_text)
    paragraphs = [p.strip() for p in paragraphs if p.strip()]
    #print(paragraphs)
    return paragraphs

def choose_option(paragraphs):
    seed_choice = input("\nChoose one option or write your own: ")
    try:
        if int(seed_choice) >= 1 and int(seed_choice)<=5:
            user_seed = paragraphs[int(seed_choice)-1]
            print("Your Choice :", user_seed)
            return user_seed
        else:
            user_seed = str(seed_choice)
            print("Your Choice :", user_seed)
            return user_seed

    except:
        user_seed = str(seed_choice)
        print("Your Choice :", user_seed)
        return user_seed
    
def read_from_file(file_path, user_seed, marker):
    
    with open(file_path, "r", encoding="utf-8") as f:
        full_text = f.read()
    
    # Find the split point
    split_index = full_text.find(marker)
    if split_index == -1:
        raise ValueError("'Input:' not found in prompt file")

    split_index += len(marker)

    # Read in two parts
    prompt1_1 = full_text[:split_index]
    prompt1_2 = full_text[split_index:]

    # Append user seed to first part
    prompt1_1 += user_seed
    # Final prompt
    prompt1 = prompt1_1 + prompt1_2
    return prompt1

############################### -------------- STEP 1 ----------------
print("\n=== STEP 1: Choose a seed. Generate a geographical location ===")
print("Options:")
print("1. Element")
print("2. Feeling")
print("3. Occupation")
print("4. A line or proverb")

choice = input("Choose option (1–4): ")

if choice == "1":
    user_seed = input("Choose an element (fire, earth, wind, water, metal, void): ")
elif choice == "2":
    user_seed = input("Enter a feeling: ")
elif choice == "3":
    user_seed = input("Enter an occupation: ")
elif choice == "4":
    user_seed = input("Write your line/proverb: ")
else:
    raise ValueError("Invalid choice")

print("Your Choice :", user_seed)


file_path = "prompts/prompt_geo_location"
prompt1 = read_from_file(file_path, user_seed, marker="Input:")



options1 = ask(MODEL_NAME, prompt1)
print("\nGenerated options:")
print(options1)

paragraphs = split_paragprahs(options1)
user_seed1 = choose_option(paragraphs=paragraphs)


########## sa fie recursiv pana cand suntem ok ########################




# # ################ -------------- STEP 2 ----------------
print("\n=== STEP 2. Generating human locations ===")
print("..............")


prompt2 = f"""
You are designing a specific human-inhabited location.

Context:
- environment: {user_seed1}

Generate 5 possible specific human locations within that environment.
Only return numbered options.
"""

options2 = ask(MODEL_NAME, prompt2)
print("\nGenerated human locations:")
print(options2)

paragraphs = split_paragprahs(options2)


print("\nChoose one human place or write your own: ")
user_seed2 = choose_option(paragraphs=paragraphs)






#######################################################################



# # ################ -------------- STEP 3 ----------------
print("\n=== STEP 3. Generating Full World ===")
print("..............")


prompt3 = f"""
Create a full descriptive world-building entry.

Context:
- environment: {user_seed1}
- human place: {user_seed2}

Generate a vivid, atmospheric description (3–6 paragraphs).
"""

final_description = ask(MODEL_NAME, prompt3)
print("\n======== FINAL SPACE DESCRIPTION ========")
print(final_description)


#### add option to edit




# # ################ -------------- STEP 4 (IMAGE) ----------------

# gen_image = input("\nGenerate an image? (y/n): ")

# if gen_image.lower() == "y":
#     prompt5 = f"""
# Create a stable-diffusion style image prompt describing:

# {final_description}

# Return only an image prompt, max 150 words.
# """

# image_prompt = ask(MODEL_NAME, prompt5)

# print("\nIMAGE PROMPT:")
# print(image_prompt)



########### Possibile problems

#### first problem i See it s too verbose ! Influenteza divergenta
#### i need it to be more succint so as to not influence me too much
#### nu stiu daca are memorie intre inputuri
#### e destul de repetitiv in idei
#### i am dat aici volcano se tot foloseste de el
### fine tuning pe basme povesti





### knowledge graph
# A. What to put in a persona KG

# Use a small set of node types that you can reliably query at runtime:

# Identity: name, age vibe, role (“archivist detective”, “ship AI”, “street mage”)

# Voice: cadence, vocabulary, taboo phrases, humor style

# Values: what they prioritize (truth, loyalty, beauty, efficiency), what they refuse

# Competencies: what they’re good at + what they’re bad at (and admit)

# Backstory anchors: 5–20 “memory pegs” (events they reference)

# Relationships: who they trust, fear, admire

# World model: their beliefs about how the setting works (magic rules, politics, tech limits)

# Goals + active quests: what they currently want in-scene

# Triggers: what makes them react strongly

# Scene constraints: how they behave in dialogue (asks questions first, interrupts, speaks in metaphors, etc.)

# B. Minimal schema (works well with LLM prompting + retrieval)

# Use triples (RDF-ish) or property graph. Example:

# (Persona:Nyx) -[:VALUES]-> (Value:Curiosity)

# (Persona:Nyx) -[:TABOO]-> (Topic:ChildHarm)

# (Persona:Nyx) -[:SPEAKS_LIKE]-> (Style:ClippedPoetic)

# (Persona:Nyx) -[:BELIEVES]-> (Rule:MagicCostsMemory)

# (Persona:Nyx) -[:WANTS_NOW]-> (Goal:MapTheCatacombs)

# (Persona:Nyx) -[:RELATIONSHIP {type:"distrust"}]-> (NPC:Mayor)

# Keep it small and queryable.

# C. How to use the KG at runtime (LLM “persona injection”)

# In your Pipecat loop (or wherever you assemble context):

# Pick a persona (or blend two).

# Query the KG for:

# Voice + taboos + goals + 3–7 relevant memory pegs

# Any edges relevant to the current location / NPC / topic

# Compile a “persona card” (150–400 tokens) and prepend it to the scene prompt.

# A good persona card structure:

# Voice rules (bullet list)

# Values + taboos (bullet list)

# Current goal + stakes (1–2 lines)

# A few memories (3–7 bullets)

# Relationship notes (1–3 bullets)

# This beats dumping the whole KG.

# D. Creating multiple personas efficiently

# Instead of building everything manually:

# Start with a template schema.

# For each persona, fill:

# 10 voice traits

# 5 values

# 5 taboos / hard boundaries

# 10 memory pegs

# 10 beliefs about the world

# 5 recurring motifs (things they mention)

# Then auto-generate edges (e.g., “if values=order → distrust=chaos factions”).

# If you want, I can give you a ready-to-use JSON schema + a small “persona card compiler” function design that you can plug into Pipecat.
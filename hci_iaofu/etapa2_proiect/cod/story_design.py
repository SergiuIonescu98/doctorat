import ollama
import re



################################################
MODEL_NAME = "story_designer"

FROM_GEMMA = 'gemma3'
FROM_LLAMA = 'llama3.2:latest'

TEMPERATURE = 0.4
SYSTEM = "You are a precise and creative world-building assistant"
##############################################

ollama.create(
              model=MODEL_NAME, 
              from_=FROM_LLAMA, 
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

########## -------------- STEP 1 ----------------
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


prompt1 = f"""
You are generating conceptual design seeds for creating a fictional space.
Input: {user_seed}

Generate 5 conceptual directions for geographical spaces inspired by the input/math the theme. 
(ex.: for angry maybe generate volcanos etc, for a bodybuilder maybe generate a mountain)
Only return a numbered list of options.
"""

options1 = ask(MODEL_NAME, prompt1)
print("\nGenerated options:")
print(options1)

paragraphs = split_paragprahs(options1)
user_seed1 = choose_option(paragraphs=paragraphs)


# ################ -------------- STEP 2 ----------------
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


# ################ -------------- STEP 3 ----------------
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




# ################ -------------- STEP 4 (IMAGE) ----------------

gen_image = input("\nGenerate an image? (y/n): ")

if gen_image.lower() == "y":
    prompt5 = f"""
Create a stable-diffusion style image prompt describing:

{final_description}

Return only an image prompt, max 150 words.
"""

image_prompt = ask(MODEL_NAME, prompt5)

print("\nIMAGE PROMPT:")
print(image_prompt)



########### Possibile problems

#### first problem i See it s too verbose ! Influenteza divergenta
#### i need it to be more succint so as to not influence me too much
#### nu stiu daca are memorie intre inputuri
#### e destul de repetitiv in idei
#### i am dat aici volcano se tot foloseste de el
### fine tuning pe basme povesti




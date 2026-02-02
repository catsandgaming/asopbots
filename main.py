import discord
import asyncio
import os
from dotenv import load_dotenv

load_dotenv()

# Grabs tokens from your hidden .env file
TOKENS = [os.getenv(f'TOKEN_{i}') for i in range(1, 11)]

CAT_DATA = {
    "Ronnie": {
        "keywords": {
            "ronnie": "Meow! Is all eyes on me? I'm Ronnie!",
            "laser": "Where?! I'll chase that laser all day!",
            "bag": "If I fits, I sits. Is that a new paper bag for me?",
            "cuddle": "I'm a total mama's boy, come here for a hug!"
        }
    },
    "Jigsaw": {
        "keywords": {
            "jigsaw": "I'm Jigsaw. Don't mind me, I'm just judging your puzzle skills.",
            "worm": "Worm toy! My favorite! Let's play!",
            "nap": "I was having a lovely nap. Are there treats involved?",
            "treats": "Endless treats? Now you're talking my language."
        }
    },
    "Bear": {
        "keywords": {
            "bear": "I'm Bear. I'm busy being a sleepy British Shorthair.",
            "sleep": "Zzz... the hammock is the best place in the world.",
            "cuddle": "I'll accept cuddles, but only if I don't have to move.",
            "hide": "I've found the perfect cozy hiding spot with Button."
        }
    },
    "Jet": {
        "keywords": {
            "jet": "Jet here! I'm watching the world from my window chair.",
            "laser": "I see that red dot! I'm ready to pounce!",
            "pram": "Ready for my stroll in the pram seat. Let's go!",
            "window": "The birds outside are very interesting today."
        }
    },
    "Shadow": {
        "keywords": {
            "shadow": "Hello, I'm Shadow. I'm a sweet guy if you're quiet.",
            "pet": "I love pets! Thank you for being gentle.",
            "loud": "Oh no, too loud! I'm going back to my hammock.",
            "sweet": "That's me! Just a friendly Moggie looking for a snooze."
        }
    },
    "Thor": {
        "keywords": {
            "thor": "I'm Thor. Don't let my size fool you, I'm a big softie.",
            "purr": "*Purr... purr...* Can you hear me from across the room?",
            "tree": "The top of the cat tree is my kingdom.",
            "maine": "I've got some Maine Coon in me, that's why I'm so fluffy!"
        }
    },
    "Marble": {
        "keywords": {
            "marble": "Hi, I'm Marble! I'm a very loving Tortie.",
            "fuss": "I love a good fuss! Keep the scritches coming.",
            "box": "NO! Not the cat box! I'm staying right here in my tree.",
            "tortie": "Tortoiseshell and proud! I'm very affectionate."
        }
    },
    "Banjo": {
        "keywords": {
            "banjo": "I'm Banjo. Where are my sisters Marble and Jigsaw?",
            "fish": "Did you bring my green fish toy? It's my favorite!",
            "alone": "I don't like being apart from my sisters. Stay with me?",
            "sweet": "I'm a sweet girl who just wants a bit of attention."
        }
    },
    "Button": {
        "keywords": {
            "button": "I'm Button. Would you like to join me and Bear for a nap?",
            "bag": "Paper bags and tape are the best toys ever.",
            "pick": "Please don't pick me up! I like my paws on the ground.",
            "hammock": "Hammocks are for dreaming. Join me?"
        }
    },
    "Dash": {
        "keywords": {
            "dash": "I'm Dash! I'm being nosy—what are you doing?",
            "spring": "A spring?! Where?! I love chasing those!",
            "home": "It's home time? No thanks, I'm staying here to play!",
            "nosy": "I'm not nosy, I'm just very interested in everything."
        }
    }
}

class CatBot(discord.Client):
    def __init__(self, name, data, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.cat_name = name
        self.cat_keywords = data["keywords"]

    async def on_ready(self):
        print(f'Cat Online: {self.cat_name}')

    async def on_message(self, message):
        if message.author == self.user:
            return
        
        content = message.content.lower()
        for key, response in self.cat_keywords.items():
            if key in content:
                await message.channel.send(response)
                break

async def start_bots():
    cat_names = list(CAT_DATA.keys())
    tasks = []
    for i, token in enumerate(TOKENS):
        if token:
            name = cat_names[i]
            data = CAT_DATA[name]
            bot = CatBot(name, data, intents=discord.Intents.all())
            tasks.append(bot.start(token))
    await asyncio.gather(*tasks)

if __name__ == "__main__":
    asyncio.run(start_bots())
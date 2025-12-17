import pandas as pd
import random
import numpy as np
import os
from datetime import datetime, timedelta

GAME_CONTEXT = {
    'CS2': {
        'entities': ['s1mple', 'ZywOo', 'NiKo', 'device',
            'ropz', 'broky', 'Twistzz', 'rain', 'frozen', 'jL',
            'B1T', 'huNter', 'Magisk',
            'flameZ', 'cadiaN', 'Jame', 'NAF', 'XANTARES',
            'KRIMZ', 'Snax', 'w0nderful'],

        'positive': {
            'actions': ['pulled off a flawless ace',
                'won an impossible 1v4 clutch',
                'dominated the entire match',
                'dropped over 35 kills',
                'hit a disgusting noscope',
                'carried the team on his back',
                'outplayed everyone in late game',
                'won the game in overtime',
                'made a perfect entry frag',
                'read the opponents like a book',
                'secured match point alone',
                'turned the game around by himself'],

            'emotions': ['that was absolutely legendary',
                'pure mechanical skill',
                'best individual performance today',
                'this is peak Counter-Strike',
                'next-level gameplay',
                'unreal consistency',
                'completely untouchable',
                'that was pure domination',
                'a true superstar moment',
                'this is why he is feared']
        },
        'negative': {
            'actions': ['missed a crucial clutch',
                'lost focus in a key round',
                'failed to hold the site',
                'got out-aimed in duels',
                'made a costly mistake',
                'collapsed under pressure',
                'lost the advantage late game',
                'overpeeked and got punished',
                'failed an easy spray',
                'threw a winning situation',
                'could not adapt to the opponents',
                'made bad mid-round calls'],

            'emotions': ['that was painful to watch',
                'a really rough performance',
                'completely out of sync',
                'this match was frustrating',
                'nothing went right today',
                'confidence clearly shaken',
                'this one hurts a lot',
                'far below expectations',
                'a disappointing showing',
                'just not his day']
        }
    },
    'Dota 2': {
        'entities': ['Yatoro', 'Mira', 'Collapse', 'TORONTOTOKYO', 'Larl',
            'Puppey', 'Dendi', 'Arteezy', 'Miracle-', 'Topson', 'Dyrachyo', 'Quin',
            'SumaiL', 'N0tail', 'KuroKy', 'Ame', 'NothingToSay', 'Malr1ne', 'skiter', 'tOfu',
            'Maybe', 'Paparazi', 'IceIceIce', 'Fly', 'Cr1t'],
        'positive': {
            'actions': ['secured a massive Rampage',
                'hard carried the late game',
                'won a decisive teamfight',
                'outplayed everyone in mid lane',
                'snowballed out of control',
                'executed a perfect smoke gank',
                'turned the game with one fight',
                'solo killed the enemy core',
                'controlled the map completely',
                'made perfect late-game decisions',
                'closed the game flawlessly',
                'dominated the laning stage'],

            'emotions': ['that was peak Dota',
                'absolute masterclass',
                'next-level decision making',
                'perfect execution',
                'this patch feels amazing',
                'pure outplay',
                'textbook gameplay',
                'mechanically unstoppable',
                'one of the best performances',
                'that was beautiful to watch']
        },
        'negative': {
            'actions': ['lost the mid lane badly',
                'threw a winning advantage',
                'failed crucial teamfights',
                'got caught out of position',
                'made a terrible buyback',
                'fell behind in farm',
                'forced bad fights',
                'fed the enemy carry',
                'missed key spell timings',
                'lost control of the map',
                'played too passively',
                'collapsed in late game'],

            'emotions': ['that was extremely frustrating',
                'everything went wrong',
                'painful decision making',
                'this loss hurts badly',
                'MMR down the drain',
                'a complete disaster',
                'hard to watch',
                'nothing clicked this game',
                'a very disappointing loss',
                'pure suffering']
        }
    },
    'PUBG': {
        'entities': ['Ubah', 'Pio', 'TGLTN', 'Kickstart', 'ibiza',
            'Jeemzz', 'Batulins', 'mxey', 'Inonix',
            'Aitzy', 'ShivFPS', 'Fuzzface', 'AIMPR',
            'Perfect1ks', 'Luke12', 'Xmpl'],

        'positive': {
            'actions': ['secured a chicken dinner',
                'won a clutch 1v4 fight',
                'dominated the final circle',
                'wiped an entire squad solo',
                'hit an insane long-range spray',
                'outplayed enemies in late zone',
                'made a perfect rotation',
                'controlled high ground',
                'survived until top 1',
                'won with aggressive positioning',
                'executed a flawless push',
                'cleaned up the final fight'],
                
            'emotions': ['that was pure survival skill',
                'incredible game sense',
                'perfect positioning',
                'absolute domination',
                'calculated and clean',
                'late game played perfectly',
                'this was textbook PUBG',
                'ice-cold performance',
                'pressure did not affect him',
                'insane composure']
        },
        'negative': {
            'actions': ['died early after a bad drop',
                'lost a crucial gunfight',
                'got caught in the open',
                'failed a rotation',
                'whiffed an easy spray',
                'misplayed the final circle',
                'got third-partied',
                'ran out of utility',
                'lost position in late game',
                'made a fatal movement mistake',
                'got knocked instantly',
                'overcommitted to a fight'],

            'emotions': ['that was frustrating',
                'a very rough match',
                'positioning was terrible',
                'everything went wrong',
                'no room for mistakes',
                'this one hurts',
                'pressure got the best of him',
                'completely avoidable loss',
                'poor decision making',
                'painful to watch']
        }
    },
    'Fortnite': {
        'entities': ['Bugha', 'Clix', 'Mongraal', 'Benjyfishy',
            'MrSavage', 'Zayt', 'Aqua', 'Tayson',
            'Kami', 'Setty', 'Savage', 'Veno',
            'Peterbot', 'Queasy', 'Th0masHD', 'Toose'],

        'positive': {
            'actions': ['secured a Victory Royale',
                'clutched the final zone',
                'outbuilt the opponent',
                'won a stacked endgame',
                'eliminated multiple players solo',
                'controlled high ground perfectly',
                'made an insane edit play',
                'survived to top 1',
                'executed a flawless rotate',
                'won with low HP',
                'dominated the lobby',
                'played endgame perfectly'],
                
            'emotions': ['mechanics were insane',
                'perfect build control',
                'elite level gameplay',
                'this was a masterclass',
                'unreal piece control',
                'calm under pressure',
                'top-tier performance',
                'that was clean',
                'pure confidence',
                'one of the best games']
        },
        'negative': {
            'actions': ['died off spawn',
                'lost high ground',
                'missed key shots',
                'got boxed and eliminated',
                'failed an edit play',
                'ran out of materials',
                'misplayed the endgame',
                'got third-partied',
                'made a bad rotate',
                'overpeeked and got punished',
                'choked the final fight',
                'got caught healing'],

            'emotions': ['that was painful',
                'a really bad game',
                'mechanics were off',
                'nothing worked today',
                'huge missed opportunity',
                'very frustrating loss',
                'pressure clearly affected him',
                'that one hurt badly',
                'far below expectations',
                'just not his game']
        }
    }
}

def generate_smart_data(filename='data/gaming_data.csv', rows=1000):
    print(f"Start generating logically consistent data ({rows} rows)")
    
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    
    data = []
    start_date = datetime.now() - timedelta(days=90)

    for _ in range(rows):
        # Game choosing
        game_name = random.choices(list(GAME_CONTEXT.keys()), weights=[0.3, 0.3, 0.2, 0.2])[0]
        context = GAME_CONTEXT[game_name]
        
        # Choose the mood of post positive/negative
        sentiment = random.choices(['positive', 'negative'], weights=[0.6, 0.4])[0]
        
        action = random.choice(context[sentiment]['actions'])
        emotion = random.choice(context[sentiment]['emotions'])
        entity = random.choice(context['entities'])
        
        template = random.randint(1, 3)
        
        if template == 1:
            text = f"[{game_name}] {entity} {action}! {emotion}."
        elif template == 2:
            text = f"[{game_name}] {entity} {action}. {emotion}."
        else:
            text = f"[{game_name}] {entity} just {action}. {emotion}."

        # data generating
        random_day = random.randint(0, 90)
        date_obj = start_date + timedelta(days=random_day)
        
        # likes depend from mood and players
        base_likes = int(np.random.normal(100, 50))
        if sentiment == 'positive':
            base_likes += random.randint(50, 200)
            
        if entity in ['s1mple', 'Yatoro', 'Peterbot', 'Jeemz', 'Toose', 'NiKo',
                      'wonderful', 'Clix', 'Bugha', 'Larl', 'Xmpl', 'Topson']:
            base_likes += random.randint(1000, 10000)

        likes = max(0, base_likes)
        
        data.append([text, date_obj.strftime('%Y-%m-%d'), likes])

    df = pd.DataFrame(data, columns=['text', 'date', 'likes'])
    df = df.sort_values(by='date')
    
    df.to_csv(filename, index=False)
    
    print(f"File saved: {filename}")
    pd.set_option('display.max_colwidth', None)
    print(df.sample(5)[['text', 'likes']])

if __name__ == "__main__":
    generate_smart_data()
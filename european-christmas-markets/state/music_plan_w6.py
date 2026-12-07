# 21 post videos (Dec 8-14). Combined with CAR_TRACKS below, no track is used more than twice in the week.
PLAN=['markets_bright_accordion.wav','markets_warm_bells.wav','markets_gentle_guitar.wav',
      'markets_deck_the_halls_piano.wav','markets_jingle_bells_accordion.wav','markets_warm_guitar.wav',
      'markets_we_wish_musicbox.wav','markets_bright_guitar.wav','markets_gentle_accordion.wav',
      'markets_jingle_bells_musicbox.wav','markets_deck_the_halls_accordion.wav','markets_warm_accordion.wav',
      'markets_bright_bells.wav','markets_we_wish_accordion.wav','markets_deck_the_halls_bells.wav',
      'markets_jingle_bells_bells.wav','markets_warm_bells.wav','markets_gentle_guitar.wav',
      'markets_bright_accordion.wav','markets_deck_the_halls_piano.wav','markets_warm_guitar.wav']
CAR_TRACKS=['markets_jingle_bells_accordion.wav','markets_we_wish_musicbox.wav','markets_bright_guitar.wav',
            'markets_gentle_accordion.wav','markets_jingle_bells_musicbox.wav','markets_deck_the_halls_accordion.wav',
            'markets_warm_accordion.wav']
if __name__=='__main__':
    from collections import Counter
    c=Counter(PLAN+CAR_TRACKS); print(len(PLAN),len(CAR_TRACKS),c.most_common(3)); import os
    print([t for t in c if not os.path.exists('/home/claude/ecm/music/'+t)])

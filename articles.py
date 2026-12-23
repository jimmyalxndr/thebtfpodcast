YOUTUBE = {
    '1': '_rdv4jM4q18',
    '2': 'R8mb9eqkyBA',
    '3': 'UgBJ0qzUfFI',
    '4': 'yYpM5UQad8E',
    '5': 'Q9RTaClxJ4I',
    '6': 'oPJEkoyH74w',
    '7': '_rBTrh-vwTc',
    '8': 'DPscSVEby6E',
    '9': 'jGg2pxO2dJc',
    '10': 'gAfFUwoGRfs',
    '11': 'fu_dPg9gH2I',
    '12': 'mA-DXs253io',
    '13': 'KeHdaO7dUnU',
    '14': 'DPqCCV0mvYc',
    '15': 'iL2_ngI3eC8',
    '16': '93toSIAvpME',
    '17': 'MV9eboauaeQ',
    '18': 'An1ksKSZTpo',
    '19': 'aZxGfd-y_30',
}

def A(kicker, headline, deck, takes, body):
    return {'kicker': kicker, 'headline': headline, 'deck': deck, 'takeaways': takes, 'body': body}

ARTICLES = {
    '1': A('Series premiere', 'What it actually takes to run a construction business',
        'Jake and Daniel open the show with 3:20am alarms, boxing before site, and the gap between a finished tower and the people who built it.',
        ['Both hosts started around 14 and never left the tools far behind.', 'Facades reward people who can hold a standard when the crane is booked and the drawings no longer match the slab.', 'Hard conversations inside a business are not optional.', 'Marketing, AI and apprentices are already changing who gets hired.'],
        '<p>Episode 1 is the origin story. Jake Gorry from Proline Group and Daniel Alizzi from Complex Facade Install sit down without a guest and talk about the part of construction most people never see.</p><p>The finished building is the easy photograph. Behind it is the early alarm, the family you are trying not to short-change, and the decision to stay in an industry that chews people up.</p>'),
    '2': A('Leadership on site', 'The warning signs every construction leader is ignoring',
        'Fresh off a 9.7-tonne panel install that had to be replanned on the crane.',
        ['Complex jobs fall over when the plan cannot be torn up in real time.', 'Culture is who stays when the job gets ugly.', 'Writing leadership standards down changes how a team behaves.'],
        '<p>Episode 2 opens on 9,700 kilo concrete panels and a method rewritten on the crane. Jake talks about writing a leadership book for his team. Daniel talks about crews that can think when the sequence dies.</p>'),
    '3': A('Family and the firm', 'Family in business is an advantage only if the standard is higher',
        'Loyalty is not a substitute for performance.',
        ['Family can be the greatest asset or the thing that sinks a company.', 'Weekly job data beats monthly reporting.', 'Leaders built from within usually outlast leaders bought in.'],
        '<p>Episode 3 is standards, loyalty and the long game. When the person on the tools is also family, the companies that last raise the bar rather than lower it.</p>'),
    '4': A('How work is actually won', 'Relationships in construction are a track record.',
        'Jobs do not go to whoever knows the right PM.',
        ['Work is won by people who deliver, then get called again.', 'Knowing the right person is worthless if the last job was a mess.'],
        '<p>The subbies who keep getting the call finished the last job clean, told the truth when it went wrong, and made the builder look good in front of the client.</p>'),
    '5': A('The pipeline', 'The next wave of Australian construction will punish unprepared subcontractors',
        'The industry is about to get busier than most businesses are built for.',
        ['Capacity has to be built before the work arrives.', 'Winners of the next five years will already have invested in people and plant.'],
        '<p>Episode 5 is the show\'s most watched conversation. The next cycle will pay the businesses that already trained people and stopped pretending a busy diary is a strategy.</p>'),
    '6': A('Guest: Adam Hall', 'Adam Hall on bankruptcy, fences, and building a national contracting brand',
        'The first guest is Managing Director of AH Fencing.',
        ['Adam and Matt Carroll started AH Fencing after years on commercial fencing sites.', 'The early years lost money. The later years built a multi-city contractor.'],
        '<p>Adam Hall built AH Fencing with schoolmate Matt Carroll in 2017. He talks bankruptcy, the first two years that did not make money, and the difference between a fencing crew and a company that can run hundreds of commercial jobs a year.</p>'),
    '7': A('Time on site', 'Australian construction is too slow for what is coming',
        'Wasted hours and the cost of pretending a late programme is just how the industry works.',
        ['Time is the most expensive material on a facade package.', 'Most delays are decisions made too late.'],
        '<p>Episode 7 is wasted time: sequences that only exist on a Gantt chart, crane days that die because one trade was not ready.</p>'),
    '8': A('Technology on site', 'Most construction businesses are five years behind and do not know it',
        'AI, software and the gap between available tools and how most subcontractors still run a job.',
        ['The technology already exists. Adoption is the bottleneck.', 'AI will not replace a good leading hand. It will expose a sloppy office.'],
        '<p>If you cannot see the job in real time, you are guessing with other people\'s money. Pair this with episode 11.</p>'),
    '9': A('Quiet markets', 'How to use a slow period without wrecking the business',
        'When the phone is quieter, the temptation is cheap work.',
        ['Chasing cheap jobs trains the market to pay you less later.', 'The advantage is built in the quiet and spent in the rush.'],
        '<p>Episode 9 is for the weeks when every conversation starts with keeping the boys going. The worst thing you can do is teach clients that you will buy work.</p>'),
    '10': A('Guest: Ethan Chittick', 'Ethan Chittick on commercial carpentry, culture and a production-line site',
        'Why the best installer is not automatically the next leading hand.',
        ['Ethan started young and built a serious Melbourne carpentry operation before 30.', 'The best tradesperson is often a poor default choice for leadership.'],
        '<p>Ethan Chittick is Director of Commercial Carpentry and co-founder of B&E Built. He left school in Year 11 and started at 21.</p>'),
    '11': A('Guest: Damien Quinn', 'Damien Quinn left Multiplex to build Visibuild. The site never left him.',
        'Fifteen years with one of Australia\'s biggest builders, then a software company.',
        ['Damien spent about 15 years at Multiplex including Sapphire Apartments, Shangri-La and Monash.', 'Visibuild is used on large Australian projects including data centres.'],
        '<p>Damien Quinn is co-founder and CEO of Visibuild. He left Multiplex because quality tools on site were still paper and hope. Visibuild later raised $6.6 million from Skip Capital.</p>'),
    '12': A('Guest: Nouri', 'Nouri on building Concrete City and the problem behind CreteMate',
        'From labourer to business owner, with full days on the tools and the office work still waiting at night.',
        ['Nouri talks about early starts, managing crews and learning the business side of concreting.', 'Unreliable labour helped drive the idea for CreteMate, connecting businesses and workers through profiles, ratings and reviews.', 'The conversation covers developing younger workers, sharing techniques and the personal cost of building a business.'],
        '<p>Nouri from Concrete City and founder of CreteMate joins Jake and Daniel for Episode 12. He talks about finding concreting after trying different trades, building a business and staying on the tools as it grows.</p><p>A difficult pour with workers failing to show up exposed a problem he wanted to solve. CreteMate grew from that experience. The conversation also covers building a personal brand, teaching other concreters and the sacrifices behind the work.</p>'),
    '13': A('Guest: Aron Little', 'Aron Little on building A2Z Traffic and learning to lead a growing business',
        'From bricklaying to traffic management, with lessons in people, systems and staying close to the work.',
        ['Aron describes growing A2Z Traffic Management to around 50 staff and 30 vehicles.', 'The conversation covers relationships, reputation and learning through difficult periods in business.', 'Aron explains how he uses systems and AI to improve accountability while staying involved on site.'],
        '<p>Aron Little, Director of A2Z Traffic Management, joins Jake and Daniel for Episode 13. He talks about leaving school young, qualifying as a bricklayer and finding his way into traffic management after working across several businesses.</p><p>The conversation follows the challenges of growing a team, backing young people and building a business that can operate beyond its owner. Aron shares his approach to service, culture and moving between the office and the front line.</p>'),
    '14': A('Guest: Irene Tartiris', 'Irene Tartiris on women in construction, respect on site and career progression',
        'From moving to Australia at 11 to coordinating commercial projects, with lessons in mentorship, boundaries and backing yourself.',
        ['Irene shares her path from architecture studies into residential and commercial construction.', 'The conversation covers project coordination, managing pressure and the support that helps people grow.', 'Irene discusses setting boundaries on site, mentoring younger women and working towards project management.'],
        '<p>Irene Tartiris joins Jake and Daniel for Episode 14. She talks about moving from Greece to Australia without speaking English, studying architecture and reaching out to builders to find her first opportunity in construction.</p><p>From coordinating finishes at Mirvac to progressing into a senior project coordinator role, Irene shares the challenges and support behind her career. The conversation explores respect on site, leadership, mentorship and the personal sacrifices that come with ambition.</p>'),
    '15': A('The early years', 'We were losing money just to go to work',
        'Jake and Daniel bring old photos and talk through what the first years actually cost.',
        ['Jake opens on his February 2006 red induction card. There is no quick way to the top. It takes time and reps.', 'Daniel\'s September 2012 photo, sitting on a roof with a bucket, is the day he nearly walked away from Complex to become a PT until Matty talked him round.', 'At 22, with a nine month old daughter and a house he could not afford, Jake moved into his factory in East Keilor and was losing money just to go to work.', 'Jake tells the story of the van he bought off his old man for $1,000, and of Ryan, who worked six weeks without pay and is now his construction manager on a $1 billion hospital job.'],
        '<p>Jake Gorry from Proline Group and Daniel Alizzi from Complex Facade Install sit down without a guest. Each of them brought a stack of old photos on an iPad, picked one of the other\'s, and asked for the story behind it.</p><p>Jake opens with his original red induction card from February 2006. There is no quick way to the top. His January 2017 photo is the move into a factory in East Keilor. He was 22, with a nine month old daughter and a house he could not afford, and he was losing money just to go to work. Daniel\'s first photo is from September 2012, sitting on a roof with a bucket. That was the day he nearly walked away from Complex to become a PT, until Matty talked him round. They stay with those years. Jake talks about the van he bought off his old man for $1,000. A Friday invoice went in at 3:30 PM and was paid by 5 PM. Daniel wrote "you will not outwork me" in his notebook after moving to Queensland at 26.</p>'),
    '16': A('Guest: Josh Griffiths', 'Josh Griffiths on big Melbourne jobs, Ironman training and two brain surgeries',
        'From starting at Multiplex at 19 to Director of Construction at PDG, with an Ironman and two rounds of brain surgery along the way.',
        ['Josh shares his path from Multiplex at 19 to project manager on 80 Collins Street at 26.', 'He talks about his first mentor, Ben Hawker, and the week he slept under his desk to finish a handover.', 'After his last Ironman in 2024 he had two rounds of brain surgery in 10 months, and kept handing over the keys.'],
        '<p>Josh Griffiths joins Jake and Daniel for Episode 16. He talks about starting at Multiplex at 19, just out of school and working on projects around the $500 million mark, then becoming project manager on 80 Collins Street at 26.</p><p>Now Director of Construction at PDG, he talks about taking on an Ironman through long weeks on a tower. After his last one in 2024 he went from the fittest he had ever been to two rounds of brain surgery in 10 months, and he was still handing over the keys.</p>'),
    '17': A('Guest: Darcy Holden', 'Darcy Holden on running Australia 108 at 25 and starting 2MORO Group',
        'Project manager on Australia 108 at 25, then founder of 2MORO Group after Covid.',
        ['Darcy was on Australia 108 from day one in 2015 and stayed nearly six years.', 'He brought in the handwritten book he made about the job, one of only five copies.', 'His team of 35, with an average age of 26, handed over 16 stages to residents while still building above them.', 'He talks about 15 nights in a row where the wind would not let them lift a single Starburst panel, and the drive home in tears.'],
        '<p>Darcy Holden joins Jake and Daniel for Episode 17. He was project manager on Australia 108 at 25, from day one in 2015 for nearly six years. Australia 108 is Melbourne\'s tallest tower, over 100 storeys and more than 300 metres in the air, and the only 100-storey tower in the southern hemisphere. Daniel worked on 108 too, so this one was a bit of a reunion.</p><p>Darcy brought in the handwritten book he made about the job, one of only five copies. He takes us from 242 piles drilled 46 metres into Southbank silt up to the Starburst, cantilevered 20 metres over City Road. He is honest about what it cost, and about starting 2MORO Group after Covid, which has just turned five.</p>',
        ),
    '18': A('Hosts only', '#18 - Do This Before You Turn 40 Or You\'ll Spend The Rest Of Your Life Wishing You Had',
        'Jake and Daniel are back in a brand new podcast room, nine months after they started and three moves later.',
        ['Adelaide is signed and sealed, and site manager Brucey has just moved his whole family there to help set it up.',
         'Daniel was sent to Queensland at 25 to run a job on his own. He interviewed his first hire at a pub and offered him a beer.',
         'Proline has spent four years building a modular system. Jake says a Kensington job would take about six weeks stick built, and they plan to do it in six days.',
         'A 60 hour week on a facade gets you around 30 hours of real work.',
         'They lock in Praxa, the productivity drink they are aiming to release in March 2027.'],
        '<p>Jake Gorry, Director of Proline Group, and Daniel Alizzi from Complex Facade Install Pty Ltd sit down without a guest. Episode 18 is recorded in their brand new podcast room, nine months after they started and three moves later. It is about taking their businesses interstate, building modular, running massive jobs, and why the old way of doing things will not hold up anymore.</p><p>Daniel opens with Adelaide, which is signed and sealed, and why you cannot copy and paste a business into a new state. He tells the story of being sent to Queensland at 25 to run a job on his own, interviewing his first hire at a pub and offering him a beer, and why Brucey is on his hip this time. They talk about taking a few of your best people with you, how every state has its own rules and its own people, and why Daniel\'s definition of success is leaving a state in a better spot than he found it. Jake walks through the modular system, what building the ground floor of Footscray Hospital piece by piece taught them about site time, and getting into Alex Hormozi\'s scaling course in Vegas. He works 80 to 100 hours a week, but he cannot do 14 hours every day in the Fab Shop for four years and expect the business to grow. On the big jobs, Daniel says you build a hospital one panel at a time and one area at a time, and that you can be the busiest idiot on the job and get zero productivity. Jake finishes on what the industry has done for his family, and they say the plan is a new episode every week next year.</p>',
        ),
    '19': A('Guest: Brad Riddle', 'Brad Riddle on racing Moab 240 and building Hurt Locker',
        'Owner of Hurt Locker, on a 240 mile ultramarathon, a gym that started with 36 members, and putting family first.',
        ['Brad went into Moab 240 carrying a fractured femur, a torn meniscus and a strained MCL, and kept it to himself.',
         'His knee kept giving way in the first 8km and he found himself at the back of a field of around 350 runners.',
         'He passed 32 people on the first night. When the weather stopped the race, he was inside the top 100.',
         'He took over a struggling Richmond gym with 36 members and turned it into Hurt Locker.',
         'He and Tim kept the business going through the COVID lockdowns with black tarps over the windows and 3am sessions in the park.'],
        '<p>Brad Riddle, owner of Hurt Locker, joins Jake and Daniel for Episode 19. He talks about taking on Moab 240, one of the hardest 240 mile ultramarathons in the world, and what it takes to build a gym from 36 members into two studios, an online coaching business and a clothing brand while raising three kids.</p><p>Brad went into Moab carrying a fractured femur, a torn meniscus and a strained MCL, and kept it to himself. His knee kept giving way in the first 8km and he found himself at the back of a field of around 350 runners. He kept repeating, "if the shot clock\'s still going, we\'re in the game", passed 32 people on the first night, and kept going through a cyclone, flooded river crossings and a sub-zero climb. When the weather stopped the race, he was inside the top 100. Halfway through, his crew told him his training partner Sean had been taken to hospital, and Brad explains how a medic spotted the warning signs that saved Sean\'s life.</p><p>Before any of that, Brad walks through how he took over a struggling Richmond gym with 36 members and turned it into Hurt Locker. He and Tim kept the business going through the COVID lockdowns with black tarps over the windows and 3am sessions in the park. Sean and Tim both walked in at a crossroads and ended up part owners. Brad also gets into the standards he holds his team to, why he thinks you have to practise what you preach, building Charlie Mike and Hurt Locker online, and why being a husband and a father comes before being an athlete.</p>',
        ),
}

# Episode 17: the RSS title still carries the old "tallest tower in the southern hemisphere" wording.
# Use our own card title and URL on this site until the platform titles are corrected.
ARTICLES['17']['card_title'] = 'Darcy Holden on running Australia 108 at 25 and starting 2MORO Group'
ARTICLES['17']['slug'] = '17-darcy-holden-australia-108-2moro-group'

# Episode 18 is hosts only, so there is no guest profile. The card and page use the RSS title.
# YouTube An1ksKSZTpo is the 9 Dec 2026 upload. Its on-platform title differs from the RSS title.

# Episode 19 is Brad Riddle of Hurt Locker. The card uses the RSS title.
# YouTube aZxGfd-y_30 is the 23 Dec 2026 upload.
# The live RSS description is shorter than the published show notes and omits the FOLLOW links,
# so the episode page uses the published notes below.
ARTICLES['19']['notes'] = (
    '<p>In Episode 19 of Behind the Facade, Jake and Daniel sit down with Brad Riddle, owner of Hurt Locker, for a conversation about taking on Moab 240, one of the hardest 240 mile ultramarathons in the world, and what it takes to build a gym from 36 members into two studios, an online coaching business and a clothing brand while raising three kids.</p>'
    '<p>Brad went into Moab carrying a fractured femur, a torn meniscus and a strained MCL, and kept it to himself. His knee kept giving way in the first 8km and he found himself at the back of a field of around 350 runners. He talks about the line he kept repeating to himself, "if the shot clock\'s still going, we\'re in the game", how he passed 32 people on the first night, and the cyclone, flooded river crossings and sub-zero climb that followed. When the weather stopped the race, he was inside the top 100. Halfway through, his crew told him his training partner Sean had been taken to hospital, and Brad explains how a medic spotted the warning signs that saved Sean\'s life.</p>'
    '<p>Before any of that, Brad walks through how he took over a struggling Richmond gym with 36 members and turned it into Hurt Locker, how he and Tim kept the business going through the COVID lockdowns with black tarps over the windows and 3am sessions in the park, and the stories of Sean and Tim, two guys who walked in at a crossroads and ended up part owners. He also gets into the standards he holds his team to, why he thinks you have to practise what you preach, building Charlie Mike and Hurt Locker online, and why being a husband and a father comes before being an athlete.</p>'
    '<p>If you\'re building a business, leading a team, or trying to chase big goals while raising a family, there\'s a lot in this one about standards, loyalty and showing up every day.</p>'
    '<p>Timestamps:</p>'
    '<p>00:00 Episode 19 and Brad\'s list of endurance achievements</p>'
    '<p>03:35 What makes Moab 240 so hard, and getting picked in the ballot</p>'
    '<p>09:56 Sean\'s journey from crane driver to part owner, and the standard at Hurt Locker</p>'
    '<p>16:29 Tim, from cutting down trees to part owner</p>'
    '<p>20:59 Keeping Hurt Locker going through the COVID lockdowns</p>'
    '<p>24:44 The culture at Hurt Locker and the people in the room</p>'
    '<p>31:22 How Hurt Locker started with 36 members</p>'
    '<p>38:45 Practise what you preach, and why it\'s called Hurt Locker</p>'
    '<p>45:03 The fractured femur nobody knew about</p>'
    '<p>52:09 "If the shot clock\'s still going, we\'re in the game"</p>'
    '<p>56:15 Coming back from the back of the field on night one</p>'
    '<p>01:03:05 The cyclone, the flooded river crossing and the climb</p>'
    '<p>01:10:58 Sean taken to hospital, and the medic who saved his life</p>'
    '<p>01:19:34 Carryover into work and family</p>'
    '<p>01:23:45 Charlie Mike and building the clothing brand</p>'
    '<p>01:32:03 Hurt Locker online, building your own app and needing the right people</p>'
    '<p>01:45:49 Question time: grit, doing hard things and juggling it all</p>'
    '<p>02:01:05 Where Brad wants Hurt Locker to be in five years</p>'
    '<p>ABOUT BEHIND THE FACADE</p>'
    '<p>Behind the Facade is a construction podcast hosted by Jake Gorry, Director of Proline Group, and Daniel Alizzi from Complex Facade Install Pty Ltd. The podcast goes behind the scenes of the facade, cladding, glazing and construction industry, sharing real conversations about business, leadership, site work, project delivery, culture and the people building the industry from the ground up.</p>'
    '<p>FOLLOW BRAD RIDDLE AND HURT LOCKER</p>'
    '<p>Website: <a href="https://hurtlockerrichmond.com.au/" target="_blank" rel="noreferrer">https://hurtlockerrichmond.com.au/</a></p>'
    '<p>Instagram: <a href="https://www.instagram.com/hurtlockerrichmond/" target="_blank" rel="noreferrer">https://www.instagram.com/hurtlockerrichmond/</a></p>'
    '<p>Facebook: <a href="https://www.facebook.com/hurtlockerrichmond/" target="_blank" rel="noreferrer">https://www.facebook.com/hurtlockerrichmond/</a></p>'
    '<p>FOLLOW JAKE GORRY AND PROLINE GROUP</p>'
    '<p>Personal LinkedIn: <a href="https://www.linkedin.com/in/jake-gorry-87b30628b/" target="_blank" rel="noreferrer">https://www.linkedin.com/in/jake-gorry-87b30628b/</a></p>'
    '<p>Company LinkedIn: <a href="https://au.linkedin.com/company/proline-aus" target="_blank" rel="noreferrer">https://au.linkedin.com/company/proline-aus</a></p>'
    '<p>Personal Instagram: <a href="https://www.instagram.com/jakegorryy/" target="_blank" rel="noreferrer">https://www.instagram.com/jakegorryy/</a></p>'
    '<p>Company Instagram: <a href="https://www.instagram.com/prolinegroupau/" target="_blank" rel="noreferrer">https://www.instagram.com/prolinegroupau/</a></p>'
    '<p>FOLLOW DANIEL ALIZZI AND COMPLEX FACADE INSTALL PTY LTD</p>'
    '<p>Personal LinkedIn: <a href="https://www.linkedin.com/in/daniel-alizzi-867595376/" target="_blank" rel="noreferrer">https://www.linkedin.com/in/daniel-alizzi-867595376/</a></p>'
    '<p>Company LinkedIn: <a href="https://www.linkedin.com/company/complex-facade-install/" target="_blank" rel="noreferrer">https://www.linkedin.com/company/complex-facade-install/</a></p>'
    '<p>Personal Instagram: <a href="https://www.instagram.com/danielalizzi03/" target="_blank" rel="noreferrer">https://www.instagram.com/danielalizzi03/</a></p>'
    '<p>Company Instagram: <a href="https://www.instagram.com/complexfacadeinstallptyltd/" target="_blank" rel="noreferrer">https://www.instagram.com/complexfacadeinstallptyltd/</a></p>'
)

"""Business facts and brand settings. Change the look here: logo, colors and font flow through every page."""
SITE='https://www.newimagedfw.com'
NAME='New Image Outdoor Living'
PHONE='(469) 952-9426'; TEL='+14699529426'
EMAIL='caine.robbins@newimagedfw.com'
HOURS='Monday to Friday, 8 AM to 5 PM'
BRAND={ # Slate + sand, picked by the owner 2027-01-01. Accent (sand) goes on slate with dark text; gold is its version for light backgrounds, never small text.
 'logo':'/assets/logo-on-light.svg','logo_dark':'/assets/logo-on-dark.svg','logo_w':1304,'logo_h':270, # files: project brand/slate-sand
 'ink':'#1f2c38','deep':'#48627a','deep2':'#3a5166','night':'#1f2c38','stone':'#f6f2ea','line':'#d6dce2','muted':'#53626f','accent':'#f0d49c','accent_dark':'#f7e3b9','gold':'#b08d57',
 'font':'Instrument Sans','font_file':'instrument-sans-latin.woff2','head':'Jost','head_file':'jost-latin.woff2',
}
SOCIAL={'Instagram':'https://www.instagram.com/newimagedfw/','Facebook':'https://www.facebook.com/NewImageOutdoorLiving','TikTok':'https://www.tiktok.com/@newimageoutdoorliving'}
MAPS='https://maps.google.com/maps?cid=14400759232333699607'
WRITE_REVIEW='https://search.google.com/local/writereview?placeid=ChIJk8Hp_NVTfqcRF1otKznG2cc'
RATING=('5.0',17,'December 2026')   # from the Google Business Profile; update by hand
# Live calendar page (Microsoft Bookings, Google appointment page...). Empty = clients request a time and the office confirms.
BOOKING_URL=''
# Companies the owner has confirmed: ('Name','https://...','what they supply'). Empty = section stays hidden.
PARTNERS=[]
# Real Google reviews. Whole sentences only, word for word.
REVIEWS=[
 ('Tanner O.','July 2026','Caine is an amazing guy! Him and his crews are all extremely professional. Thank you new image!',''),
 ('DarMar C.','May 2026','Caine & his crew did a fantastic job on my fence. We highly recommend him.','Fence'),
 ('Kevin K.','November 2025',"Caine and his team did a fantastic job on our new 8' board-on-board cedar fence.",'Fence'),
 ('Margarita F.','April 2022','They built a pergola in my back yard. Service and quality were excellent and always on time.','Pergola'),
 ('Michelle M.','August 2022','We built a covered patio in our backyard and had a great experience!','Covered patio'),
 ('Steve B.','May 2022','End product was really high quality and team was flexible and responsive.',''),
 ('Jonathan S.','June 2022','We had our entire fence redone and extended on one side, driveway widened, and a patio slab added.','Fence and concrete'),
]
S='/services/outdoor-living/'
SERVICES=[ # slug, nav name, h1, title, one line, hero photo, gallery photos
 ('patio-covers','Patio covers','Patio covers in Dallas–Fort Worth','Patio Cover Builder in Dallas–Fort Worth','A solid roof, tied into the house, with fans and lights.','covered-patio-cedar-posts',['covered-patio-cedar-side','gable-patio-cover','gable-patio-cover-build']),
 ('pergolas-patio-covers','Pergolas','Pergola builder in Dallas–Fort Worth','Cedar Pergola Builder in Dallas–Fort Worth','Cedar, steel and louvered shade on concrete footings.','pergola-dining-kitchen',['attached-pergola-brick','attached-pergola-patio','poolside-pergola-kitchen','pergola-beam-detail']),
 ('outdoor-kitchens','Outdoor kitchens','Outdoor kitchens in Dallas–Fort Worth','Outdoor Kitchen Builder in Dallas–Fort Worth','Stone islands with gas, power and water run to code.','pergola-kitchen-pasture',['grill-island-limestone','poolside-pergola-kitchen','pergola-dining-kitchen','garden-pergola-view']),
 ('concrete-hardscaping','Concrete and stone','Patios, concrete and stonework in Dallas–Fort Worth','Patio, Concrete & Hardscape Contractor in Dallas','Stamped patios, walkways, walls and steps.','limestone-terrace-lighting',['stamped-patio-white-brick','pergola-stone-path','stepping-pads-turf','stamped-walk-turf']),
 ('decks-patios','Decks','Composite and cedar decks in Dallas–Fort Worth','Deck Builder in Dallas–Fort Worth | Composite & Cedar','Solid frames, clean borders, railings that match the house.','composite-deck-stone-wall',['composite-deck-rail','composite-deck-stairs','composite-deck-pattern','cedar-deck']),
 ('turf-putting-greens','Turf and putting greens','Artificial turf and putting greens in Dallas–Fort Worth','Artificial Turf & Putting Greens in Dallas–Fort Worth','A flat, draining base under every yard.','turf-stepping-pads-pool',['turf-pool-sunset','turf-backyard','turf-dog','turf-pool-edge']),
 ('fencing','Fences and gates','Cedar fences and gates in Dallas–Fort Worth','Fence Company in Dallas–Fort Worth | Cedar & Iron','Board-on-board cedar on steel posts set in concrete.','fence-corner-cap',['gate-iron-insert','fence-steel-posts','fence-sloped-yard','drive-gate']),
 ('outdoor-lighting','Landscape lighting','Landscape and outdoor lighting in Dallas–Fort Worth','Landscape & Outdoor Lighting in Dallas–Fort Worth','Warm light on steps, trees and stone.','limestone-terrace-lighting',['permanent-roofline','christmas-roofline']),
 ('fire-pits-features','Fire pits and water features','Fire pits, fireplaces and water features in Dallas–Fort Worth','Fire Pit & Outdoor Fireplace Builder in Dallas–Fort Worth','Gas and wood fire built into the patio.','garden-pergola-view',[]),
 ('permanent-lighting','Permanent roofline lighting','Permanent roofline lighting in Dallas–Fort Worth','Permanent Holiday & Roofline Lighting in Dallas','One install, every holiday, run from your phone.','permanent-roofline',['color-roofline','christmas-roofline']),
 ('christmas-lights','Christmas light installation','Christmas light installation in Dallas–Fort Worth','Christmas Light Installation in Dallas–Fort Worth','Designed, hung, maintained and taken down.','christmas-roofline',['holiday-walkway','color-roofline']),
]
CITIES={ # slug: name, photos, nearby
 'dallas':('Dallas',['poolside-pergola-kitchen','covered-patio-cedar-posts','fence-stained-run'],['highland-park','preston-hollow','farmers-branch']),
 'highland-park':('Highland Park',['limestone-terrace-lighting','covered-patio-cedar-side','gate-iron-insert'],['university-park','preston-hollow','dallas']),
 'university-park':('University Park',['pergola-dining-kitchen','turf-dog','gate-star-insert'],['highland-park','preston-hollow','dallas']),
 'preston-hollow':('Preston Hollow',['limestone-terrace-lighting','garden-pergola-view','fence-corner-cap'],['university-park','highland-park','addison']),
 'plano':('Plano',['attached-pergola-brick','fence-corner-cap','turf-backyard'],['mckinney','addison','wylie']),
 'mckinney':('McKinney',['gable-patio-cover','turf-pool-sunset','permanent-roofline'],['plano','wylie','sachse']),
 'southlake':('Southlake',['poolside-pergola-kitchen','turf-pool-view','fence-gate-corner'],['westlake','farmers-branch','addison']),
 'westlake':('Westlake',['pergola-beam-detail','limestone-terrace-lighting','pergola-kitchen-pasture'],['southlake','plano','farmers-branch']),
 'rockwall':('Rockwall',['pergola-kitchen-pasture','gable-patio-cover','composite-deck-stairs'],['rowlett','sunnyvale','wylie']),
 'rowlett':('Rowlett',['composite-deck-stairs','pergola-path-turf','turf-pool-edge'],['rockwall','sachse','sunnyvale']),
 'wylie':('Wylie',['fence-stained-run','stamped-walk-turf','turf-fence-line'],['sachse','plano','rowlett']),
 'sachse':('Sachse',['composite-deck-rail','grill-island-limestone','color-roofline'],['wylie','rowlett','plano']),
 'sunnyvale':('Sunnyvale',['attached-pergola-patio','fence-sloped-yard','pergola-kitchen-pasture'],['rockwall','rowlett','dallas']),
 'addison':('Addison',['stamped-patio-white-brick','attached-pergola-brick','turf-shade-tree'],['farmers-branch','plano','preston-hollow']),
 'farmers-branch':('Farmers Branch',['composite-deck-house','fence-steel-posts','turf-shade-tree'],['addison','dallas','plano']),
}
AR='/service-areas/'
REDIRECTS={ # every address either old site ever used
 '/services/':S,'/services/covered-patios/':S+'patio-covers/','/services/pergolas/':S+'pergolas-patio-covers/','/services/outdoor-kitchens/':S+'outdoor-kitchens/','/services/fire-features/':S+'fire-pits-features/','/services/hardscape/':S+'concrete-hardscaping/','/services/decks/':S+'decks-patios/','/services/fences/':S+'fencing/','/services/lighting-and-audio/':S+'outdoor-lighting/',
 '/highland-park/':AR+'highland-park/','/university-park/':AR+'university-park/','/preston-hollow/':AR+'preston-hollow/','/dallas/':AR+'dallas/','/quote/':'/book/','/thanks/':'/',
 AR+'arlington/':AR,AR+'garland/':AR,AR+'little-elm/':AR,
 AR+'westlake/outdoor-living/pergolas-patio-covers/':AR+'westlake/',AR+'sachse/outdoor-living/pergolas-patio-covers/':AR+'sachse/',AR+'university-park/outdoor-living/decks-patios/':AR+'university-park/',
}
PROJECTS=[ # slug, title, summary, hero, facts, sections[(heading,text,[photos])]
 ('poolside-pergola-kitchen','Poolside pergola and outdoor kitchen','A pool with a bare slab and thin grass became a place to cook, eat and swim.','poolside-pergola-kitchen',
  ['Stained cedar pergola on concrete footings','Limestone kitchen with built-in grill','Stamped concrete patio and stepping pads','Artificial turf and river rock borders'],
  [('Before','The pool was the only reason to go outside. The slab around it had no shade, and the grass under the trees had mostly given up.',['pool-yard-before']),
   ('Footings, posts and forms','Every pergola post stands on its own concrete footing, poured before the patio. The walkway pads were formed at the same stage, while the ground was already open.',['pergola-build-posts','pergola-build-frame','walkway-forms']),
   ('Finished','The kitchen wraps one corner of the pergola, a few steps from the pool. Stepping pads connect the house, the kitchen and the water, and turf replaced the grass that would not grow in the shade.',['pergola-stone-path','turf-stepping-pads-pool','pergola-beam-detail','garden-pergola-view'])]),
 ('composite-deck-rebuild','Composite deck rebuild','Worn red boards, replaced with composite that never needs stain.','composite-deck-rail',
  ['Tear-out of the old boards','Low-maintenance composite decking','Chevron pattern with a center breaker board','Black railing and new steps'],
  [('Before','The old boards were worn and pulling loose at the steps. We took them up first, because the frame underneath decides what the new deck needs.',['composite-deck-before','composite-deck-old-frame']),
   ('Finished','Gray composite is laid in a chevron, with a breaker board down the middle so the cut ends meet cleanly. The black railing follows the line of the stone wall below.',['composite-deck-stone-wall','composite-deck-stairs','composite-deck-house'])]),
 ('limestone-terraces','Lit limestone terraces','A steep backyard, cut into level terraces with stone walls, wide steps and a green.','limestone-terrace-lighting',
  ['Limestone walls and caps','Wide stone steps with lights under each tread','Turf lawn and putting green','Planting beds between levels'],
  [('The slope became the feature','Each wall holds back one step of the hill, which leaves a flat lawn at the bottom and a putting green at the top. The lights sit under the stone treads, so you see the glow and not the bulb.',[])]),
]

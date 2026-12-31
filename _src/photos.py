"""Real New Image job photos. Run once to (re)build assets/img from originals; build.py only reads PHOTOS.
Originals: project files, website/photo-originals. Run: python3 photos.py <that folder>
key: (source file, alt text, group)"""
O='outdoor-living__outdoor-living-project-dfw-';F='fencing__cedar-privacy-fence-install-dfw-';U='turf__artificial-turf-install-dfw-'
PHOTOS={
'poolside-pergola-kitchen':(O+'21','Stained cedar pergola beside a pool with a limestone outdoor kitchen and stamped concrete patio','Pergolas'),
'pergola-dining-kitchen':('outdoor-living__*concrete-pads-turf-side-yard','Cedar pergola with dining set, stone grill island and artificial turf','Pergolas'),
'pergola-stone-path':(O+'39','Stamped concrete stepping pads set in river rock leading to a cedar pergola','Concrete'),
'pergola-path-turf':(O+'20','Stepping pad walkway through artificial turf to a cedar pergola and pool','Concrete'),
'pergola-beam-detail':(O+'38','Looking up through stained cedar pergola rafters over an outdoor dining set','Pergolas'),
'turf-stepping-pads-pool':(O+'36','Artificial turf backyard with stamped concrete stepping pads to a pool','Turf'),
'stepping-pads-turf':(O+'19','Stamped concrete stepping pads set flush in artificial turf','Concrete'),
'garden-pergola-view':(O+'40','Flower bed and stepping pads with a cedar pergola and stone kitchen behind','Pergolas'),
'pool-yard-before':(O+'11','Backyard with a pool, bare slab and thin grass before construction','Build'),
'pergola-build-posts':(O+'13','Crew setting cedar pergola posts on concrete footings','Build'),
'pergola-build-frame':(O+'14','Cedar pergola frame standing on new concrete footings','Build'),
'walkway-forms':(O+'16','Wood forms for a stepping pad walkway before the concrete pour','Build'),
'covered-patio-cedar-posts':(O+'41','Attached patio cover with stained cedar posts and wood ceiling on a brick home','Patio covers'),
'covered-patio-cedar-side':(O+'42','Long attached cedar patio cover over a new concrete patio','Patio covers'),
'gable-patio-cover':(O+'53','Gable patio cover with stained cedar posts and truss on a gray home','Patio covers'),
'gable-patio-cover-build':(O+'52','Gable patio cover framing in progress','Build'),
'pergola-kitchen-pasture':(O+'03','Attached pergola with a stone outdoor kitchen and seating facing open pasture','Kitchens'),
'attached-pergola-patio':(O+'32','Large attached pergola over a patio with planters and turf','Pergolas'),
'grill-island-limestone':('outdoor-living__built-in-bull-grill*','Built-in grill in a chopped limestone island with stainless doors','Kitchens'),
'attached-pergola-brick':('outdoor-living__attached-stained-cedar-pergola*','Attached stained cedar pergola with a privacy wall on a brick home','Pergolas'),
'composite-deck-pattern':('outdoor-living__composite-pool-deck*','Gray composite pool deck with a diagonal inlay pattern','Decks'),
'composite-deck-stairs':(O+'09','Composite deck with wide stairs and black railing','Decks'),
'composite-deck-stone-wall':(O+'10','Raised composite deck with black railing above a stone retaining wall','Decks'),
'composite-deck-rail':(O+'55','Composite deck with chevron boards, step and black aluminum railing','Decks'),
'composite-deck-house':('@composite-deck-after','Finished gray composite deck beside a brick home','Decks'),
'composite-deck-before':('@composite-deck-before','Rotted red wood deck before replacement','Build'),
'composite-deck-old-frame':(O+'07','Old deck frame exposed after the boards were removed','Build'),
'cedar-deck':('@cedar-deck-after','New cedar deck built around a mature tree','Decks'),
'cedar-deck-before':('@cedar-deck-before','Old courtyard deck stripped to its frame','Build'),
'limestone-terrace-lighting':('@terrace-lighting','Limestone retaining walls, lit steps and turf on a terraced backyard at dusk','Stone'),
'stamped-patio-white-brick':('outdoor-living__stamped-concrete-patio*','Stamped concrete patio along a white brick home with turf','Concrete'),
'stamped-walk-turf':('outdoor-living__stamped*turf-walkway','Stamped concrete pads and patio with artificial turf','Concrete'),
'turf-pool-sunset':('@pool-turf-after','Artificial turf around a pool and spa at sunset','Turf'),
'turf-pool-before':('@pool-turf-before','Side yard by a pool with crushed rock base before turf','Build'),
'turf-pool-edge':(U+'14','Artificial turf installed tight to pool coping','Turf'),
'turf-pool-view':(U+'15','Pool with artificial turf border and brick home','Turf'),
'turf-backyard':(U+'24','Full artificial turf backyard with cedar fence','Turf'),
'turf-fence-line':(U+'26','Artificial turf yard with cedar privacy fence','Turf'),
'turf-dog':(U+'09','Puppy running on new artificial turf','Turf'),
'turf-shade-tree':(U+'05','Artificial turf under a large shade tree','Turf'),
'turf-flagstone':('turf__pool-turf-flagstone*|turf__*flagstone-border','Artificial turf between a pool and a flagstone border','Turf'),
'fence-corner-cap':('fencing__fencing-hero','Stained board-on-board cedar fence with cap and trim','Fences'),
'fence-gate-corner':(F+'02','Cedar fence with matching gate and black hardware','Fences'),
'fence-steel-posts':(F+'22','Cedar fence on galvanized steel posts seen from inside the yard','Fences'),
'fence-stained-run':(F+'07','Long run of dark stained cedar fence with top cap','Fences'),
'gate-iron-insert':(F+'16','Cedar walk gate with a wrought iron insert','Fences'),
'gate-star-insert':(F+'36','Cedar double gate with a metal star insert','Fences'),
'fence-sloped-yard':(F+'49','Stepped cedar fence following a sloped yard','Fences'),
'drive-gate':(F+'19','Steel-framed cedar driveway gate','Fences'),
'fence-modern-black':(F+'33','Black stained privacy fence','Fences'),
'christmas-roofline':('outdoor-living__christmas-lights-hero','Warm white Christmas lights on a two-story brick home','Lighting'),
'permanent-roofline':('outdoor-living__permanent-lighting-hero','Warm white roofline lighting on a single-story brick home at dusk','Lighting'),
'color-roofline':('outdoor-living__multicolor-rgb*','Color roofline lighting on a two-story brick home at night','Lighting'),
'holiday-walkway':('outdoor-living__full-christmas*','Holiday lights along the roofline and front walk','Lighting'),
}
if __name__=='__main__':
    import glob,os,json,sys
    from PIL import Image,ImageOps
    src,out=sys.argv[1],'../assets/img';os.makedirs(out,exist_ok=True);meta={}
    for k,(s,alt,g) in PHOTOS.items():
        c=[]
        for q in s.split('|'):
            c+=glob.glob(f'{src}/{q[1:]}.jpg') if q[0]=='@' else glob.glob(f'{src}/{q}-w*')
        if not c: print('MISSING',k,s);continue
        im=ImageOps.exif_transpose(Image.open(c[0])).convert('RGB')
        sizes=[]
        for w in(480,960,1600):
            if w>im.width*1.02: continue
            r=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS);r.save(f'{out}/{k}-{w}.webp',quality=76,method=6);sizes.append(w)
        meta[k]=dict(w=im.width,h=im.height,sizes=sizes)
    json.dump(meta,open('content/photos.json','w'),indent=0)


import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import json
import os
import uuid
from datetime import datetime
from PIL import Image
from openai import OpenAI

# ----------------------------------
# CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="LIFEVERSE AI",
    page_icon="🌎",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, "data")
UPLOADS = os.path.join(BASE, "uploads")

os.makedirs(DATA, exist_ok=True)
os.makedirs(UPLOADS, exist_ok=True)

PLACES_FILE = os.path.join(DATA, "places.json")
CHARACTERS_FILE = os.path.join(DATA, "characters.json")
EVENTS_FILE = os.path.join(DATA, "events.json")

# ----------------------------------
# FILE MANAGEMENT
# ----------------------------------

def load_json(path, default):
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return default
    return default

def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

if "places" not in st.session_state:
    st.session_state.places = load_json(
        PLACES_FILE,
        [
            {"name": "My College", "type": "College"},
            {"name": "My Home", "type": "Home"},
            {"name": "City Mall", "type": "Shopping Mall"},
            {"name": "My Park", "type": "Park"}
        ]
    )

if "characters" not in st.session_state:
    st.session_state.characters = load_json(CHARACTERS_FILE, [])

if "events" not in st.session_state:
    st.session_state.events = load_json(EVENTS_FILE, [])

if "messages" not in st.session_state:
    st.session_state.messages = []

if "selected_character" not in st.session_state:
    st.session_state.selected_character = None

# ----------------------------------
# AI CONNECTION
# ----------------------------------

def get_api_key():
    try:
        return st.secrets.get("OPENAI_API_KEY", "")
    except Exception:
        return os.getenv("OPENAI_API_KEY", "")

def ai_response(prompt, mode, character):
    key = get_api_key()

    if not key:
        return (
            "హాయ్! నేను నీ Virtual Character. 😄 "
            "నువ్వు చెప్పేది వింటాను. ఇంకా AI conversations "
            "కోసం API key configure చేయాల్సి ఉంటుంది."
        )

    try:
        client = OpenAI(api_key=key)

        instructions = {
            "Happy 😊": "Be cheerful, funny, friendly and positive.",
            "Sad 😢": "Be empathetic, kind and supportive. Never judge.",
            "Angry 😡": (
                "Allow the user to express frustration. "
                "Respond with playful humor and help them calm down. "
                "Do not encourage real-world violence or threats."
            ),
            "Funny 😂": "Be extremely funny, playful and entertaining."
        }

        result = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": (
                        f"You are a fictional virtual character named "
                        f"{character}. {instructions[mode]} "
                        "You are in a virtual entertainment world. "
                        "Do not claim to be the real person represented "
                        "by an uploaded photograph."
                    )
                },
                {"role": "user", "content": prompt}
            ],
            temperature=0.85,
            max_tokens=350
        )

        return result.choices[0].message.content

    except Exception as e:
        return f"AI connection issue: {str(e)}"

# ----------------------------------
# DESIGN
# ----------------------------------

st.markdown("""
<style>
.stApp {
    background: #090D19;
    color: #F3F5FF;
}
[data-testid="stSidebar"] {
    background: #11182A;
}
.main-title {
    font-size: 42px;
    font-weight: 900;
    color: #A78BFA;
}
.subtitle {
    color: #A6B1C9;
    font-size: 16px;
}
.metric-card {
    background: linear-gradient(135deg,#182542,#241B40);
    border: 1px solid #35436B;
    border-radius: 16px;
    padding: 20px;
    margin-bottom: 10px;
}
.section-title {
    color: #C4B5FD;
    font-size: 25px;
    font-weight: 800;
}
</style>
""", unsafe_allow_html=True)

# ----------------------------------
# SIDEBAR
# ----------------------------------

st.sidebar.markdown("# 🌎 LIFEVERSE AI")
st.sidebar.caption("Your Real Life. Your Virtual World.")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "🏠 Dashboard",
        "🌎 Explore 3D World",
        "👤 Character Studio",
        "🗺️ My Places",
        "💬 AI Experience",
        "📅 Life Timeline"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Your virtual life starts here.")

# ----------------------------------
# DASHBOARD
# ----------------------------------

if page == "🏠 Dashboard":

    st.markdown(
        '<div class="main-title">Welcome to LIFEVERSE AI 🌎</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="subtitle">Create your world. '
        'Meet your characters. Relive your moments.</div>',
        unsafe_allow_html=True
    )

    st.write("")

    a, b, c = st.columns(3)

    with a:
        st.markdown(
            f'<div class="metric-card"><h2>🌎 {len(st.session_state.places)}</h2>'
            '<p>Virtual Places</p></div>',
            unsafe_allow_html=True
        )

    with b:
        st.markdown(
            f'<div class="metric-card"><h2>👥 {len(st.session_state.characters)}</h2>'
            '<p>Characters</p></div>',
            unsafe_allow_html=True
        )

    with c:
        st.markdown(
            f'<div class="metric-card"><h2>📖 {len(st.session_state.events)}</h2>'
            '<p>Life Memories</p></div>',
            unsafe_allow_html=True
        )

    st.markdown("## ✨ Your Virtual Universe")

    components.html("""
    <div style="background:linear-gradient(120deg,#171A3B,#34205C);
        border-radius:20px;padding:35px;text-align:center;
        color:white;font-family:Arial;">
        <div style="font-size:65px;">🌌</div>
        <h1>LIFEVERSE</h1>
        <p>Every day is a new world. Every memory is an adventure.</p>
        <p style="color:#C4B5FD;">Explore • Experience • Express • Enjoy</p>
    </div>
    """, height=230)

    st.markdown("### Quick Actions")

    x, y, z = st.columns(3)

    with x:
        if st.button("🌎 Explore World", use_container_width=True):
            st.session_state.quick_page = "🌎 Explore 3D World"
            st.rerun()

    with y:
        if st.button("👤 Create Character", use_container_width=True):
            st.session_state.quick_page = "👤 Character Studio"
            st.rerun()

    with z:
        if st.button("💬 Talk to AI", use_container_width=True):
            st.session_state.quick_page = "💬 AI Experience"
            st.rerun()

# ----------------------------------
# 3D WORLD
# ----------------------------------

elif page == "🌎 Explore 3D World":

    st.markdown('<div class="section-title">🌎 My 3D Virtual World</div>',
                unsafe_allow_html=True)

    st.write("Explore your virtual city using your mouse and keyboard.")
    st.caption("Use W, A, S, D to move. Drag the mouse to look around.")

    place_names = [p["name"] for p in st.session_state.places]

    components.html(f"""
    <div id="life-world"
      style="width:100%;height:540px;border-radius:18px;overflow:hidden;
      background:#10152C;position:relative;">
      <div id="world-label" style="
        position:absolute;z-index:5;top:12px;left:12px;
        color:white;background:#111827CC;padding:10px;
        border-radius:10px;font-family:Arial;">
        🌎 LIFEVERSE OPEN WORLD
      </div>
    </div>

    <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/controls/OrbitControls.js"></script>

    <script>
    const container = document.getElementById("life-world");
    const scene = new THREE.Scene();
    scene.background = new THREE.Color(0x11152d);
    scene.fog = new THREE.Fog(0x11152d, 25, 100);

    const camera = new THREE.PerspectiveCamera(
        60, container.clientWidth/540, 0.1, 200
    );
    camera.position.set(14,13,18);

    const renderer = new THREE.WebGLRenderer({{
        antialias:true
    }});
    renderer.setSize(container.clientWidth,540);
    renderer.setPixelRatio(Math.min(window.devicePixelRatio,2));
    container.appendChild(renderer.domElement);

    const controls = new THREE.OrbitControls(camera,renderer.domElement);
    controls.enableDamping = true;
    controls.target.set(0,0,0);

    scene.add(new THREE.HemisphereLight(0xffffff,0x526080,2));

    const light = new THREE.DirectionalLight(0xffffff,2);
    light.position.set(10,20,10);
    scene.add(light);

    const ground = new THREE.Mesh(
        new THREE.PlaneGeometry(100,100),
        new THREE.MeshStandardMaterial({{
            color:0x252D48
        }})
    );
    ground.rotation.x=-Math.PI/2;
    scene.add(ground);

    const grid = new THREE.GridHelper(100,50,0x626B99,0x333D5F);
    scene.add(grid);

    const places = {json.dumps(place_names)};

    const colors = [
        0x8B5CF6,0x06B6D4,0xF59E0B,
        0xEC4899,0x10B981,0x6366F1
    ];

    places.forEach((name,i)=>{{
        const x = (i%3)*12-12;
        const z = Math.floor(i/3)*12-6;

        const building = new THREE.Mesh(
            new THREE.BoxGeometry(5,5,5),
            new THREE.MeshStandardMaterial({{
                color:colors[i%colors.length]
            }})
        );
        building.position.set(x,2.5,z);
        scene.add(building);

        const labelCanvas=document.createElement("canvas");
        labelCanvas.width=512;
        labelCanvas.height=128;
        const ctx=labelCanvas.getContext("2d");
        ctx.fillStyle="#ffffff";
        ctx.font="bold 34px Arial";
        ctx.textAlign="center";
        ctx.fillText(name.substring(0,22),256,75);

        const texture=new THREE.CanvasTexture(labelCanvas);
        const sprite=new THREE.Sprite(
            new THREE.SpriteMaterial({{map:texture}})
        );
        sprite.position.set(x,6.5,z);
        sprite.scale.set(7,1.75,1);
        scene.add(sprite);
    }});

    // Virtual player
    const player = new THREE.Group();

    const body = new THREE.Mesh(
        new THREE.CapsuleGeometry(0.65,1.1,4,8),
        new THREE.MeshStandardMaterial({{color:0xA78BFA}})
    );
    body.position.y=1.2;
    player.add(body);

    const head = new THREE.Mesh(
        new THREE.SphereGeometry(0.55,24,24),
        new THREE.MeshStandardMaterial({{color:0xF4C6A0}})
    );
    head.position.y=2.35;
    player.add(head);

    scene.add(player);

    const keys={{}};
    window.addEventListener("keydown",e=>keys[e.key.toLowerCase()]=true);
    window.addEventListener("keyup",e=>keys[e.key.toLowerCase()]=false);

    function animate(){{
        requestAnimationFrame(animate);

        if(keys["w"]) player.position.z-=0.12;
        if(keys["s"]) player.position.z+=0.12;
        if(keys["a"]) player.position.x-=0.12;
        if(keys["d"]) player.position.x+=0.12;

        controls.target.lerp(
            new THREE.Vector3(
                player.position.x,
                1.5,
                player.position.z
            ),0.035
        );

        controls.update();
        renderer.render(scene,camera);
    }}

    animate();

    window.addEventListener("resize",()=>{{
        camera.aspect=container.clientWidth/540;
        camera.updateProjectionMatrix();
        renderer.setSize(container.clientWidth,540);
    }});
    </script>
    """, height=560)

    st.info("This is our first interactive 3D prototype. Next versions will add detailed interiors, avatar animations and walkable environments.")

# ----------------------------------
# CHARACTER STUDIO
# ----------------------------------

elif page == "👤 Character Studio":

    st.markdown('<div class="section-title">👤 AI Character Studio</div>',
                unsafe_allow_html=True)

    st.write("Create your own virtual characters.")

    with st.form("character_form"):
        character_name = st.text_input("Character Name")
        character_type = st.selectbox(
            "Character Style",
            ["3D Human", "Cartoon", "Fantasy", "Funny Character"]
        )
        relationship = st.selectbox(
            "Character Type",
            ["My Avatar", "Friend", "Family", "Other"]
        )
        description = st.text_area("Character Personality")
        photo = st.file_uploader(
            "Upload a photo (with permission)",
            type=["jpg","jpeg","png"]
        )

        consent = st.checkbox(
            "I have the necessary permission to use this photo."
        )

        submitted = st.form_submit_button(
            "✨ Create Virtual Character"
        )

        if submitted:
            if not character_name.strip():
                st.error("Please enter a character name.")
            elif photo is not None and not consent:
                st.error("Please confirm photo permission.")
            else:
                character_id = str(uuid.uuid4())[:8]
                photo_path = None

                if photo is not None:
                    photo_path = os.path.join(
                        UPLOADS,
                        character_id + "_" + photo.name
                    )
                    with open(photo_path,"wb") as f:
                        f.write(photo.getbuffer())

                new_character = {
                    "id": character_id,
                    "name": character_name,
                    "style": character_type,
                    "relationship": relationship,
                    "description": description,
                    "photo": photo_path,
                    "created": datetime.now().strftime("%Y-%m-%d %H:%M")
                }

                st.session_state.characters.append(new_character)
                save_json(CHARACTERS_FILE,st.session_state.characters)

                st.success("Your virtual character was created!")

    st.divider()
    st.subheader("My Characters")

    if not st.session_state.characters:
        st.info("No characters yet. Create your first character above.")

    for char in st.session_state.characters:
        with st.container(border=True):
            left,right=st.columns([1,3])

            with left:
                if char.get("photo") and os.path.exists(char["photo"]):
                    st.image(char["photo"],width=120)
                else:
                    st.markdown("# 👤")

            with right:
                st.markdown(f"### {char['name']}")
                st.write(char["style"],"|",char["relationship"])
                st.caption(char.get("description",""))

                if st.button("Select Character",key="select_"+char["id"]):
                    st.session_state.selected_character=char["name"]
                    st.success("Selected "+char["name"])

# ----------------------------------
# MY PLACES
# ----------------------------------

elif page == "🗺️ My Places":

    st.markdown('<div class="section-title">🗺️ Create Your Places</div>',
                unsafe_allow_html=True)

    st.write("Your world, your favourite places, your rules.")

    with st.form("place_form"):
        place_name=st.text_input("Enter Place Name")
        place_type=st.selectbox(
            "Place Category",
            [
                "College","Office","Shopping Mall","Home",
                "Temple","Park","Beach","Restaurant",
                "Cinema","Travel Destination","Custom Place"
            ]
        )

        if st.form_submit_button("➕ Add Place"):
            if place_name.strip():
                st.session_state.places.append({
                    "name":place_name.strip(),
                    "type":place_type
                })
                save_json(PLACES_FILE,st.session_state.places)
                st.success("New place added!")
            else:
                st.error("Enter a place name.")

    st.divider()
    st.subheader("My Virtual Locations")

    for i,place in enumerate(st.session_state.places):
        with st.container(border=True):
            a,b=st.columns([4,1])
            a.write(f"📍 **{place['name']}**")
            a.caption(place["type"])

            if b.button("Delete",key=f"delete_place_{i}"):
                st.session_state.places.pop(i)
                save_json(PLACES_FILE,st.session_state.places)
                st.rerun()

# ----------------------------------
# AI EXPERIENCE
# ----------------------------------

elif page == "💬 AI Experience":

    st.markdown('<div class="section-title">💬 AI Virtual Experience</div>',
                unsafe_allow_html=True)

    st.write("Talk, express yourself and enjoy your virtual moments.")

    modes=[
        "Happy 😊",
        "Sad 😢",
        "Angry 😡",
        "Funny 😂"
    ]

    mode=st.selectbox("Choose Your Emotion",modes)

    character_names=[
        c["name"] for c in st.session_state.characters
    ]

    if character_names:
        default_character=(
            st.session_state.selected_character
            if st.session_state.selected_character in character_names
            else character_names[0]
        )
        selected=st.selectbox(
            "Choose Virtual Character",
            character_names,
            index=character_names.index(default_character)
        )
    else:
        selected=st.text_input(
            "Enter a fictional character name",
            value="Virtual Friend"
        )

    st.divider()

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    prompt=st.chat_input("Express your feelings or start a conversation...")

    if prompt:
        st.session_state.messages.append({
            "role":"user",
            "content":prompt
        })

        with st.chat_message("user"):
            st.write(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Your virtual character is thinking..."):
                response=ai_response(prompt,mode,selected)
                st.write(response)

        st.session_state.messages.append({
            "role":"assistant",
            "content":response
        })

        st.rerun()

    st.divider()
    st.subheader("🎙️ Voice Conversation")

    audio=st.audio_input("Record your voice message")

    if audio is not None:
        if st.button("Transcribe and Send Voice Message"):
            key=get_api_key()

            if not key:
                st.warning(
                    "Configure OPENAI_API_KEY to enable voice transcription."
                )
            else:
                try:
                    client=OpenAI(api_key=key)
                    transcription=client.audio.transcriptions.create(
                        model="whisper-1",
                        file=("voice.wav",audio.getvalue(),"audio/wav")
                    )

                    spoken_text=transcription.text
                    st.write("You said:",spoken_text)

                    answer=ai_response(spoken_text,mode,selected)

                    st.session_state.messages.append({
                        "role":"user","content":spoken_text
                    })
                    st.session_state.messages.append({
                        "role":"assistant","content":answer
                    })

                    st.success("Voice message processed!")
                    st.write("AI:",answer)

                except Exception as e:
                    st.error(str(e))

    if st.session_state.messages:
        last_message=st.session_state.messages[-1]["content"]
        safe_message=json.dumps(last_message)

        components.html(f"""
        <button onclick="speak()" style="
            padding:12px 20px;border:0;border-radius:10px;
            background:#8B5CF6;color:white;font-weight:bold;
            cursor:pointer;">
            🔊 Speak Latest AI Response
        </button>
        <script>
        function speak(){{
            const message={safe_message};
            const speech=new SpeechSynthesisUtterance(message);
            speech.lang="en-IN";
            speech.rate=1;
            window.speechSynthesis.cancel();
            window.speechSynthesis.speak(speech);
        }}
        </script>
        """,height=65)

    if st.button("Clear Conversation"):
        st.session_state.messages=[]
        st.rerun()

# ----------------------------------
# LIFE TIMELINE
# ----------------------------------

elif page == "📅 Life Timeline":

    st.markdown('<div class="section-title">📅 My Life Timeline</div>',
                unsafe_allow_html=True)

    st.write("Save the moments of your real life.")

    with st.form("event_form"):
        event_name=st.text_input("What happened?")
        event_place=st.selectbox(
            "Where did it happen?",
            [p["name"] for p in st.session_state.places]
        )
        emotion=st.selectbox(
            "How did you feel?",
            ["Happy 😊","Sad 😢","Angry 😡","Funny 😂","Normal 😐"]
        )
        event_details=st.text_area("Describe the experience")

        if st.form_submit_button("Save Life Memory"):
            if event_name.strip():
                st.session_state.events.append({
                    "title":event_name,
                    "place":event_place,
                    "emotion":emotion,
                    "details":event_details,
                    "time":datetime.now().strftime("%Y-%m-%d %H:%M")
                })

                save_json(EVENTS_FILE,st.session_state.events)
                st.success("Life memory saved!")
            else:
                st.error("Enter an event title.")

    st.divider()
    st.subheader("Your Memories")

    if not st.session_state.events:
        st.info("Your life timeline is waiting for its first memory.")

    for event in reversed(st.session_state.events):
        with st.container(border=True):
            st.markdown(f"### {event['emotion']} {event['title']}")
            st.caption(
                f"📍 {event['place']} | {event['time']}"
            )
            st.write(event["details"])

st.divider()
st.caption(
    "LIFEVERSE AI | Your Real Life. Your Virtual World. Your Rules."
)

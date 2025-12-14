from django.shortcuts import render

# ===== Country Page =====
def country(request):
    return render(request, 'explorer/country.html')


# ===== States Page =====
def states(request):
    country = request.GET.get('country')
    states_list = []

    if country == 'India':
        states_list = [
            "Andhra Pradesh", "Arunachal Pradesh", "Assam", "Bihar", "Chhattisgarh",
            "Goa", "Gujarat", "Haryana", "Himachal Pradesh", "Jharkhand",
            "Karnataka", "Kerala", "Madhya Pradesh", "Maharashtra", "Manipur",
            "Meghalaya", "Mizoram", "Nagaland", "Odisha", "Punjab",
            "Rajasthan", "Sikkim", "Tamil Nadu", "Telangana", "Tripura",
            "Uttar Pradesh", "Uttarakhand", "West Bengal"
        ]

    return render(request, 'explorer/states.html', {'states': states_list})


# ===== Temples Page =====
def temples(request):
    state = request.GET.get('state')
    temple_list = []

    # Example: Andhra Pradesh Temples
    if state == 'Andhra Pradesh':
        temple_list = [
            {"name": "Tirumala Tirupati Temple", "image": "tirupati.jpg"},
            {"name": "Srisailam Mallikarjuna Temple", "image": "srisailam.jpg"},
            {"name": "Kanaka Durga Temple", "image": "kanaka_durga.jpg"},
            {"name": "Simhachalam Temple", "image": "simhachalam.jpg"},
            {"name": "Annavaram Temple", "image": "annavaram.jpg"},
            {"name": "Ahobilam Temple", "image": "ahobilam.jpg"},
            {"name": "Yaganti Temple", "image": "yaganti.jpg"},
            {"name": "Lepakshi Temple", "image": "lepakshi.jpg"},
            {"name": "Draksharamam Temple", "image": "draksharamam.jpg"},
            {"name": "Dwaraka Tirumala", "image": "dwaraka_tirumala.jpg"}
        ]

    # Example: You can add other states later
    # elif state == 'Telangana':
    #     temple_list = [{"name": "...", "image": "..."}]

    return render(request, 'explorer/temples.html', {'temples': temple_list, 'state': state})
from django.shortcuts import render

# ... (country, states, and temples functions remain unchanged) ...

# ===== Temple Detail Page (EXPANDED DETAIL) =====
# from django.shortcuts import render # Already present at the top of your file

# ... (country, states, and temples functions remain unchanged) ...

# ===== Temple Detail Page (UPDATED WITH MAP COORDINATES) =====
def temple_detail(request):
    temple_name = request.GET.get('temple')

    # Temple info dictionary with highly detailed entries for all 10 AP temples
    temples_info = {
        "Tirumala Tirupati Temple": {
            "image": "tirupati.jpg",
            "description": "The **Holistic Seven Hills of Lord Venkateswara** is one of the world's most visited holy sites. This ancient Vaishnavite temple is dedicated to Lord Venkateswara, a form of Vishnu, and is famously known as the richest temple in the world by earnings. The temple complex includes the main Vimana (Ananda Nilayam) and is a prime example of Dravidian architecture. The main festival is the Brahmotsavam, celebrated grandly every year.",
            "prasadam": "**Tirupati Laddu** (a registered Geographical Indication product), Vada, and Pongal.",
            "nearby": ["Sri Kalahasti Temple (famous for Rahu-Ketu Puja)", "Kapila Theertham (sacred waterfall)", "Chakra Theertham", "Sila Thoranam (Natural Arch)"],
            "coords": "13.6833,79.3500" # Latitude, Longitude for Tirumala
        },
        "Srisailam Mallikarjuna Temple": {
            "image": "srisailam.jpg",
            "description": "A rare spiritual junction, this temple is significant as both one of the **12 Jyotirlingas (Lord Shiva)** and one of the **18 Shakti Peethas (Goddess Bhramaramba)**. Situated on the Nallamala Hills, the architecture showcases a blend of Pallava, Chalukya, and Vijayanagara styles. The temple's location in the dense forest adds to its mystical and historical appeal.",
            "prasadam": "Coconut Prasad, Pulihora (Tamarind Rice), and the unique 'Srisailam Prasadam'.",
            "nearby": ["Akka Mahadevi Cave Temple (requires boat and trekking)", "Srisailam Dam on the Krishna River", "Patalaganga (to touch the river water)", "Shikhareswara Swamy Temple (viewpoint)"],
            "coords": "16.0733,78.8787" # Latitude, Longitude for Srisailam
        },
        "Kanaka Durga Temple": {
            "image": "kanaka_durga.jpg",
            "description": "Perched majestically on the **Indrakeeladri Hill** overlooking the Krishna River, this temple is dedicated to Goddess Kanaka Durga. Legend says Arjuna performed penance here to get Pasupatastra from Lord Shiva. The temple is especially vibrant during the Dasara (Navaratri) festival, attracting millions of devotees for darshan of the goddess in various forms.",
            "prasadam": "Laddu, Pulihora, and Daddojanam (Curd Rice).",
            "nearby": ["Prakasam Barrage (offers a beautiful river view)", "Undavalli Caves (ancient rock-cut architecture)", "Bhavani Island (river resort)"],
            "coords": "16.5204,80.6121" # Latitude, Longitude for Kanaka Durga, Vijayawada
        },
        "Simhachalam Temple": {
            "image": "simhachalam.jpg",
            "description": "Dedicated to **Sri Varaha Lakshmi Narasimha Swamy**, this temple is a marvel of Chalukya and Ganga architecture. The most unique aspect is that the main deity is covered in a thick layer of sandalwood paste ('Chandan') throughout the year, revealed only for 12 hours on the auspicious day of **Akshaya Tritiya (Chandanotsavam)**.",
            "prasadam": "Puliyodarai (Tamarind Rice) and Payasam.",
            "nearby": ["Rushikonda Beach", "Kailasagiri Hill Park (famous for Shiva-Parvati statue)", "Bheemili Beach"],
            "coords": "17.7770,83.2505" # Latitude, Longitude for Simhachalam
        },
        "Annavaram Temple": {
            "image": "annavaram.jpg",
            "description": "Located atop the **Ratnagiri Hill**, this temple is dedicated to Sri Veera Venkata Satyanarayana Swamy. It is a major pilgrimage center for devotees who wish to perform the **Satyanarayana Vratam** (ritual worship of Lord Vishnu) for prosperity and success. The temple structure is unique, built in the form of a chariot.",
            "prasadam": "Rava Laddu, Ksheerannam (milk sweet), and Panchamrutham.",
            "nearby": ["Pampa River (offers scenic views)", "Mamidilova (Valley of Mangoes)"],
            "coords": "17.2917,82.0469" # Latitude, Longitude for Annavaram
        },
        "Ahobilam Temple": {
            "image": "ahobilam.jpg",
            "description": "This is the only Kshetram where all **nine forms of Lord Narasimha** (the half-man, half-lion incarnation of Vishnu) are worshipped. Divided into Upper Ahobilam and Lower Ahobilam, visiting all nine temples requires a significant trek through dense forest and hills, offering a profound religious and adventurous experience.",
            "prasadam": "Chakkera Pongali (Sweet Rice), and Curd Rice.",
            "nearby": ["Prahalada Mettu (where Prahalada is believed to have studied)", "Ugra Stambham (where Narasimha emerged)", "Bhargava Theertham"],
            "coords": "15.1375,78.7188" # Latitude, Longitude for Ahobilam
        },
        "Yaganti Temple": {
            "image": "yaganti.jpg",
            "description": "Dedicated to **Lord Shiva (Uma Maheswara Swamy)**, this temple complex features natural caves (used by Sages Agastya and Vemana for meditation) and the holy **Agastya Pushkarini** pond. It is most famous for the ever-growing statue of the **Basavanna (Nandi)**, which reportedly increases in size every 20 years.",
            "prasadam": "Ariselu (Sweet Rice Cake) and Chakrapongali.",
            "nearby": ["Belum Caves (India's second-largest cave system, near Kurnool)", "Mahanandi Temple (another important Shiva shrine)"],
            "coords": "15.4217,78.3683" # Latitude, Longitude for Yaganti
        },
        "Lepakshi Temple": {
            "image": "lepakshi.jpg",
            "description": "The **Virabhadra Temple** is a masterpiece of Vijayanagara architectural genius. It is renowned for the famous **'Hanging Pillar'** (one of the 70 pillars does not touch the ground) and spectacular murals on the ceiling. A massive, monolithic **Nandi statue** sits about 200 meters from the temple complex, adding to its historical significance.",
            "prasadam": "Sweet Pongal and Vada.",
            "nearby": ["Giant Monolithic Nandi Statue", "Sito Mett (believed to be Sita's footprint)", "Pillar of Hanging (inside the temple)"],
            "coords": "13.8400,77.6047" # Latitude, Longitude for Lepakshi
        },
        "Draksharamam Temple": {
            "image": "draksharamam.jpg",
            "description": "One of the five famous **Pancharama Kshetras** dedicated to Lord Shiva. It is also known as Dakshina Kasi. The temple features a unique two-storey structure with the lingam reaching up to the second floor. Inscriptions dating back to the 9th and 10th centuries highlight its historical and cultural importance under the Eastern Chalukyas.",
            "prasadam": "Pulihora and Laddu.",
            "nearby": ["Kovvuru (another Pancharama Kshetram)", "Rajamahendravaram (Rajahmundry)", "Kotipalli (Siva Temple)"],
            "coords": "16.9056,82.0232" # Latitude, Longitude for Draksharamam
        },
        "Dwaraka Tirumala": {
            "image": "dwaraka_tirumala.jpg",
            "description": "Affectionately known as **'Chinna Tirupati' (Small Tirupati)**, this temple is dedicated to Lord Venkateswara. Its uniqueness lies in having **two main deities** in the Sanctum Sanctorum—one is a fully visible, self-manifested idol and the other is a half-idol installed by the Sage Dwaraka, symbolizing the balance of visible and invisible divinity.",
            "prasadam": "Laddu, Vada, and Atirasam.",
            "nearby": ["Kolleru Lake (one of India's largest freshwater lakes and a bird sanctuary)", "Eluru (nearby city)"],
            "coords": "16.9691,81.3323"
        }
    }

    info = temples_info.get(temple_name, {})

    return render(request, 'explorer/temple_detail.html', {'temple_name': temple_name, 'info': info})
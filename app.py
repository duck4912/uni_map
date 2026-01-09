import streamlit as st
import networkx as nx
from PIL import Image, ImageDraw
import heapq  
import dane   

st.set_page_config(page_title="Nawigacja UJD", layout="centered")

def algorytm_dijkstra(graf, start, cel):
    kolejka = [(0, start)]
    
    dystanse = {wezel: float('inf') for wezel in graf.nodes}
    dystanse[start] = 0
    
    poprzednicy = {wezel: None for wezel in graf.nodes}

    while kolejka:
        obecny_koszt, obecny_wezel = heapq.heappop(kolejka)

        if obecny_wezel == cel:
            break

        if obecny_koszt > dystanse[obecny_wezel]:
            continue

        for sasiad in graf.neighbors(obecny_wezel):
            waga_krawedzi = graf[obecny_wezel][sasiad]['weight']
            nowy_koszt = obecny_koszt + waga_krawedzi

            if nowy_koszt < dystanse[sasiad]:
                dystanse[sasiad] = nowy_koszt
                poprzednicy[sasiad] = obecny_wezel
                heapq.heappush(kolejka, (nowy_koszt, sasiad))

    sciezka = []
    krok = cel
    
    if dystanse[cel] == float('inf'):
        raise Exception("Nie ma połączenia między tymi punktami!")

    while krok is not None:
        sciezka.insert(0, krok) 
        krok = poprzednicy[krok]
    
    return sciezka

def main():
    st.title("Nawigacja UJD")
    st.subheader("Budynek Armii Krajowej 13/15")
    
    st.caption("Wykorzystano własną implementację algorytmu Dijkstry.")

    G = nx.Graph()
    for nazwa, info in dane.wezly.items():
        G.add_node(nazwa, pos=(info["x"], info["y"]), pietro=info["pietro"], typ=info["typ"])
    for start, koniec, waga in dane.krawedzie:
        G.add_edge(start, koniec, weight=waga)

    punkty_do_wyboru = [
        n for n in G.nodes 
        if G.nodes[n]['typ'] not in ['korytarz', 'polaczenie', 'zakret']
    ]
    punkty_do_wyboru.sort()

    col1, col2 = st.columns(2)
    with col1:
        idx_start = punkty_do_wyboru.index("p0_winda") if "p0_winda" in punkty_do_wyboru else 0
        start_node = st.selectbox("Gdzie jesteś?", punkty_do_wyboru, index=idx_start)
    with col2:
        koniec_node = st.selectbox("Gdzie chcesz iść?", punkty_do_wyboru)

    if st.button("Prowadź do celu", type="primary"):
        szukaj_trasy(G, start_node, koniec_node)

def szukaj_trasy(G, start, koniec):
    try:
        sciezka = algorytm_dijkstra(G, start, koniec)
        
        st.success(f"Znaleziono trasę! ({len(sciezka)} węzłów)")

        pietra_w_trasie = sorted(list(set(G.nodes[n]['pietro'] for n in sciezka)))

        for pietro in pietra_w_trasie:
            rysuj_mape(pietro, sciezka, G)

    except Exception as e:
        st.error(f"Nie udało się wyznaczyć trasy: {e}")

def rysuj_mape(pietro, sciezka, G):
    try:
        nazwa_pliku = f"mapa_p{pietro}.png" 
        image = Image.open(nazwa_pliku).convert("RGB")
        draw = ImageDraw.Draw(image)
        
        width, height = image.size
        linia_grubosc = int(width * 0.012) 
        kropka_r = int(width * 0.015)

        for i in range(len(sciezka) - 1):
            u = sciezka[i]
            v = sciezka[i+1]
            if G.nodes[u]['pietro'] == pietro and G.nodes[v]['pietro'] == pietro:
                pos1 = G.nodes[u]['pos']
                pos2 = G.nodes[v]['pos']
                draw.line([pos1, pos2], fill="red", width=linia_grubosc)

        start_globalny = sciezka[0]
        cel_globalny = sciezka[-1]

        if G.nodes[start_globalny]['pietro'] == pietro:
            x, y = G.nodes[start_globalny]['pos']
            draw.ellipse((x-kropka_r, y-kropka_r, x+kropka_r, y+kropka_r), fill="#4A884A", outline="black")
            
        if G.nodes[cel_globalny]['pietro'] == pietro:
            x, y = G.nodes[cel_globalny]['pos']
            draw.ellipse((x-kropka_r, y-kropka_r, x+kropka_r, y+kropka_r), fill="#233A2D", outline="white")

        st.image(image, caption=f"Mapa - Piętro {pietro}", use_container_width=True)
        
        punkty_na_pietrze = [p for p in sciezka if G.nodes[p]['pietro'] == pietro]
        ostatni_punkt_na_pietrze = punkty_na_pietrze[-1]
        
        if ostatni_punkt_na_pietrze != cel_globalny:
             st.info(f"Skorzystaj z windy lub schodów, aby zmienić piętro")

    except FileNotFoundError:
        st.warning(f"Brakuje pliku mapy: {nazwa_pliku}")

if __name__ == "__main__":
    main()
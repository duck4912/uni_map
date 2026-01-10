
# UniMap - Indoor Navigation System 🏢📍
![App Demo](<img width="1500" height="1215" alt="image" src="https://github.com/user-attachments/assets/2a0cd801-3c23-414d-b8f0-840216505321" />
)
**UniMap** is an interactive web application designed for indoor navigation within university buildings, specifically tailored for the building at **Armii Krajowej 13/15**. The system enables users to calculate and visualize the shortest paths between rooms, offices, and service points across multiple floors.

## 🚀 Features

* **Shortest Path Calculation**: Implements a custom **Dijkstra's Algorithm** for precise route finding.
* **Multi-floor Navigation**: Seamlessly connects different levels using stairs and elevators.
* **Dynamic Visualization**: Routes are drawn in real-time on building floor plans using the **Pillow (PIL)** library.
* **User-Friendly Interface**: An intuitive web UI built with **Streamlit** for easy point selection.
* **Smart Routing Weights**: Navigation logic accounts for the "cost" of moving between floors to ensure the most logical path is chosen.

## 🛠️ Tech Stack

* **Python**: Core logic and algorithm implementation.
* **Streamlit**: Web interface and interactive components.
* **NetworkX**: Management of the building's logical graph structure.
* **Pillow (PIL)**: Image processing for drawing routes on map backgrounds.
* **Heapq**: Priority queue management for optimal algorithm performance.

## 📂 Project Structure

* `app.py`: The main application file (UI, logic, and visualization).
* `dane.py`: Data file containing the graph's nodes (coordinates) and edges (connections).
* `mapa_pX.png`: Static floor plan images (where X is the floor number).

## ⚙️ Installation & Running

1. **Clone the repository**:
 ```
   git clone [https://github.com/duck4912/uni_map.git](https://github.com/duck4912/uni_map.git)
   cd uni_map
   ```
   
 2.  **Install requirements**:
	```
	pip install streamlit networkx pillow
	```

3. **Run the application**:

```
streamlit run app.py
```
## 🧠 How it Works

The application operates based on a **mathematical graph model**:

1.  **Graph Representation**: Using **NetworkX**, the building layout is stored as nodes (rooms, junctions) and edges (corridors). Each node contains $(x, y)$ pixel coordinates and floor information.
    
2.  **Pathfinding Logic**: A custom implementation of **Dijkstra's Algorithm** calculates the most efficient route. It minimizes the "weight" (distance) between the start and end points.
    
3.  **Smart Weighting**: To ensure realistic navigation, stairs and elevators are assigned higher weights. This prevents the algorithm from suggesting floor changes unless it is the only or significantly shorter way.
    
4.  **Dynamic Drawing**: Once the path is calculated, the **Pillow (PIL)** library:
    
    -   Identifies the required floor plans.
        
    -   Opens the corresponding `.png` files.
        
    -   Draws a red line connecting the calculated coordinates.
        
    -   Adds markers for the start (Green) and destination (Dark Green).
        
5.  **Web Interface**: **Streamlit** handles the user input and renders the final processed images in a browser-friendly format.

## 📂 Project Structure

-   `app.py`: Main script containing the UI, the Dijkstra algorithm, and the visualization logic.
    
-   `dane.py`: Data file with the definition of all building nodes and their connections.
    
-   `mapa_pX.png`: Static background images of floor plans (where X is the floor number).

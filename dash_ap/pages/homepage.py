import dash
from dash import Dash, html, dcc, callback, Output, Input
import plotly.express as px
import os
import PIL

a = os.getcwd()

image_path = os.path.abspath(a+'/components/cups.png')
pil_cups = PIL.Image.open(image_path)

image_path = os.path.abspath(a+'/components/teams.png')
pil_teams = PIL.Image.open(image_path)

image_path = os.path.abspath(a+'/components/tournaments.png')
pil_tournaments = PIL.Image.open(image_path)

image_path = os.path.abspath(a+'/components/about5.png')
pil_about = PIL.Image.open(image_path)

image_path = os.path.abspath(a+'/components/capa.png')
pil_capa_page = PIL.Image.open(image_path)



dash.register_page(__name__, path='/') 

# Define the layout of the app
layout = html.Div([
    html.Div([
        html.A(html.Img(src=pil_cups, style={'width': '17.5vw', 'height': '19.5vh','marginRight': '125px','boxShadow': '0px 10px 20px rgba(0, 0, 0, 0.30)','borderRadius': '20px', 'marginBottom': '10px'}),  href='/'),
        # Right section with message box (removed dropdown)
        html.Div([
            html.Div([
                html.H3("FIFA World Cup Dashboard", style={'fontFamily': 'Arial, sans-serif', 'fontWeight': 'bold', 'fontSize': '24px', 'marginBottom': '10px'}),
                html.P("This dashboard covers the FIFA World Cup tournaments throughout history, encompassing data on winners, hosting countries, matches, and additional details. It also includes information on the Women’s World Cup, facilitating comparisons between both tournaments.\n\nNote: Dashboard doesn’t include 2023 Women’s World Cup Data.\n\n\nThis project is part of the Masters in Data Science - Advanced Data Visualization course.", style={'fontFamily': 'Arial, sans-serif', 'fontSize': '16px'}),
            ], style={'boxShadow': '0px 10px 20px rgba(0, 0, 0, 0.30)', 'borderRadius': '20px', 'padding': '20px', 'marginTop': '10px', 'marginBottom': '10px'}),
        ]),
    ], style={'display': 'flex', 'alignItems': 'flex-start', 'margin': 'auto', 'borderRadius': '20px', 'marginBottom': '20px'}),
    
    html.Div([
        # Left section with images
        html.Div([
            html.A(html.Img(src=pil_tournaments, style={'width': '13.5vw', 'height': '5vh', 'boxShadow': '0px 10px 20px rgba(0, 0, 0, 0.30)', 'borderRadius': '20px', 'marginBottom': '10px'}), href='/tournaments'),
            html.A(html.Img(src=pil_teams, style={'width': '13.5vw', 'height': '5vh', 'boxShadow': '0px 10px 20px rgba(0, 0, 0, 0.30)', 'borderRadius': '20px', 'marginBottom': '10px'}), href='/teams'),
            html.Img(src=pil_about, style={'width': '13.5vw', 'height': '5vh', 'boxShadow': '0px 10px 20px rgba(0, 0, 0, 0.30)', 'borderRadius': '20px', 'marginBottom': '10px'}),
        ], style={'display': 'flex', 'flexDirection': 'column', 'marginRight': '35px', 'marginBottom': '20px'}),  # Add margin here

        # Right section with message box and dropdown
        html.Div([
            html.Div([
        html.Img(src=pil_capa_page, style={'width': '60vw', 'height': '60vh', 'boxShadow': '0px 10px 20px rgba(0, 0, 0, 0.30)', 'borderRadius': '20px','position': 'relative', 'left': '10.5vw', 'top':'2.5vh',}),
    ], style={'display': 'flex', 'justifyContent': 'center', 'alignItems': 'center', 'flexDirection': 'column'}),
        ]),
    ], style={'display': 'flex', 'alignItems': 'center', 'margin': 'auto', 'borderRadius': '20px', 'marginBottom': '20px'}),

    
    # Authors box aligned to the left
    html.Div([
        html.Div([
            html.Div([
                html.H1('Authors:', style={'position': 'relative', 'height': '2vh', 'left': '1vw','top': '2.5vh', 'fontSize': '1.3vw', 'lineHeight': '1.89vh'}),
                html.H2('Diogo Dória', style={'width': '20vw', 'top': '4vh', 'fontSize': '1.2vw', 'position': 'relative', 'height': '2vh', 'left':' 1vw', 'lineHeight': '1.67vh'}),
                html.H2('Luís Seco', style={'width': '20vw', 'top': '4vh', 'fontSize': '1.2vw', 'position': 'relative', 'height': '2vh', 'left':' 1vw', 'lineHeight': '1.67vh'}),
                
                html.H2('2020246139', style={'width': '20vw', 'top': '-3.5vh', 'fontSize': '1.2vw', 'position': 'relative', 'height': '2vh', 'left': '10vw', 'lineHeight': '1.67vh'}),
                html.H2('2020211927', style={'width': '20vw', 'top': '-3.5vh', 'fontSize': '1.2vw', 'position': 'relative', 'height': '2vh', 'left': '10vw', 'lineHeight': '1.67vh'}),
                html.H2('MECD - VAD - 2023/2024', style={'left':'3vw', 'width': '20vw', 'top': '-2vh', 'fontSize': '1.2vw', 'position': 'relative', 'height': '5vh', 'left': '3vw', 'lineHeight': '1.67vh'})
            ], style={'transform':' translatey(-115vh)','fontFamily': 'Arial, sans-serif', 'fontStyle': 'normal', 'color': '#000000', 'backgroundColor': '#F6F7FB', 
                'position': 'relative', 'width': '18vw', 'height': '20vh', 'left': '0.5vw', 'top':'47.5vh', 'background': '#FFFFFF', 'boxShadow': '0px 4px 20px rgba(0, 0, 0, 0.15)', 'borderRadius': '20px'}),
        ]),  
    ]),

])






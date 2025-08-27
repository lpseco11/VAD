import base64
import PIL.Image
import dash
from dash import Dash, html, dcc, callback, Output, Input
import plotly.graph_objects as go
import pandas as pd
import plotly.express as px
import PIL
import os
dash.register_page(__name__, path='/teams')
a = os.getcwd()
# Load World Cup goals and matches data
df_goals_man = pd.read_csv(a+'/dataframes/man_goals.csv')
df_matches_man = pd.read_csv(a+'/dataframes/man_matches.csv')
df_goals_women = pd.read_csv(a+'/dataframes/women_goals.csv')
df_matches_women = pd.read_csv(a+'/dataframes/women_matches.csv')
df_man_goalscorers = pd.read_csv(a+'/dataframes/best_man_goalscorers.csv')
df_women_goalscorers = pd.read_csv(a+'/dataframes/best_women_goalscorers.csv')
df_man_results = pd.read_csv(a+'/dataframes/man_results.csv')
df_women_results = pd.read_csv(a+'/dataframes/women_results.csv')
df_overall_man_goals = pd.read_csv(a+'/dataframes/overall_man_goals.csv')
df_overall_women_goals = pd.read_csv(a+'/dataframes/overall_women_goals.csv')
df_man_goals_minute = pd.read_csv(a+'/dataframes/mans_goals_minutes.csv')
df_women_goals_minute = pd.read_csv(a+'/dataframes/womens_goals_minutes.csv')
df_man_shirts = pd.read_csv(a+'/dataframes/man_shirt_goals.csv')
df_women_shirts = pd.read_csv(a+'/dataframes/women_shirt_goals.csv')

image_path = os.path.abspath(a+'/components/tournaments.png')
tournament_img = PIL.Image.open(image_path)

image_path = os.path.abspath(a+'/components/teams.png')
teams_img = PIL.Image.open(image_path)

image_path =os.path.abspath(a+'/components/about5.png')
about_img =  PIL.Image.open(image_path)

image_path1 = os.path.abspath(a+'/components/ic_world_cup.png')
pil_cup = PIL.Image.open(image_path1)

image_path3 = os.path.abspath(a+'/components/cupw.png')
w_cup = PIL.Image.open(image_path3)

# Define the teams available for selection
men_teams = df_matches_man.columns[1:]
women_teams = df_matches_women.columns[1:]


# Create options for selecting men's or women's data
gender_options = [{'label': 'Men', 'value': 'Men'}, {'label': 'Women', 'value': 'Women'}]

# Define the layout of the app
layout = html.Div([
   html.H1("Teams Dashboard", style={'textAlign': 'center', 'fontFamily': 'Cabin', 'fontSize': '9.5vh', 'margin': 'auto', 'width': '50%', 'position': 'absolute', 'top': '45px', 'left': '-15vw', 'right': '0'}),
   
   html.Div([
        html.A(html.Img(id='cups-img2', style={'width': '10.5vw', 'height': '17.5vh','marginRight': '125px','boxShadow': '0px 10px 20px rgba(0, 0, 0, 0.30)','borderRadius': '20px'}),  href='/'),
        html.Div([
            html.H1('Authors:', style={'position': 'relative', 'height': '2vh', 'left': '1vw','top': '2.5vh', 'fontSize': '1.3vw', 'lineHeight': '1.89vh'}),
                html.H2('Diogo Dória', style={'width': '20vw', 'top': '4vh', 'fontSize': '1.2vw', 'position': 'relative', 'height': '2vh', 'left':' 1vw', 'lineHeight': '1.67vh'}),
                html.H2('Luís Seco', style={'width': '20vw', 'top': '4vh', 'fontSize': '1.2vw', 'position': 'relative', 'height': '2vh', 'left':' 1vw', 'lineHeight': '1.67vh'}),
                
                html.H2('2020246139', style={'width': '20vw', 'top': '-3.5vh', 'fontSize': '1.2vw', 'position': 'relative', 'height': '2vh', 'left': '10vw', 'lineHeight': '1.67vh'}),
                html.H2('2020211927', style={'width': '20vw', 'top': '-3.5vh', 'fontSize': '1.2vw', 'position': 'relative', 'height': '2vh', 'left': '10vw', 'lineHeight': '1.67vh'}),
                html.H2('MECD - VAD - 2023/2024', style={'left':'3vw', 'width': '20vw', 'top': '-2vh', 'fontSize': '1.2vw', 'position': 'relative', 'height': '5vh', 'left': '3vw', 'lineHeight': '1.67vh'}),
        ], style={'width': '22.5vw', 'height': '22.5vh','marginLeft': 'auto', 'marginRight': '76px','boxShadow': '0px 5px 10px rgba(0, 0, 0, 0.15)','borderRadius': '20px'}),  # Adjust margin here
    ], style={'display': 'flex', 'justifyContent': 'flex-start', 'alignItems': 'center', 'margin': 'auto', 'marginBottom': '20px'}),


   html.Div([
       html.A(html.Img(src=tournament_img,style={'position': 'relative', 'width': '11vw', 'height': '5vh', 'top': '12.5vh', 'borderRadius': '15px', 'boxShadow': '0px 4px 20px rgba(0, 0, 0, 0.25)', 'left':'0vw'}), href='/tournaments'),
       dcc.Location(id='url', refresh=False),
   ],style={'cursor': 'pointer', 'maxWidth': '11vw'}),
   html.Div([
       html.A(html.Img(src=teams_img,style={'position': 'relative', 'width': '11vw', 'height': '5vh', 'top': '14.5vh', 'borderRadius': '15px', 'boxShadow': '0px 4px 20px rgba(0, 0, 0, 0.25)', 'left':'0vw'}), href='/teams'),
       dcc.Location(id='url', refresh=False),
   ]),
   html.Div([
       html.A(html.Img(src=about_img,style={'position': 'relative', 'width': '11vw', 'height': '5vh', 'top': '16.5vh', 'borderRadius': '15px', 'boxShadow': '0px 4px 20px rgba(0, 0, 0, 0.25)', 'left':'0vw'}), href='/about'),
       dcc.Location(id='url', refresh=False),
   ]),
    html.Div([
        dcc.Dropdown(
            id='gender-dropdown',
            options=gender_options,
            clearable=False,
            value='Men',  # Default value
            style={'width': '150px','borderRadius': '15px','top':'-6vh'}
        )
    ],style= {'position':'relative', 'fontFamily': 'Cabin', 'top':'-90px',}),
    html.Div([
        html.P("Use this dropdown menu to select the team you wish to delve into for a comprehensive analysis. This selection will allow you to explore in-depth insights into the performance and consistency of the chosen team over various years. By choosing a specific team, you will unlock detailed graphical representations showcasing key metrics such as goals and matches played in the World Cup, the top 10 goal scorers associated with the team, and a breakdown of match results for the selected team and gender.",style={'position':'relative', 'fontFamily': 'Cabin','left':'1vw','top':'0.5vw'}),
        dcc.Dropdown(
            id='team-dropdown',
            options=[{'label': team, 'value': team} for team in men_teams],
            value='Brazil',  # Default value
            clearable = False,
            style={'width': '150px','left':'1vw','borderRadius': '15px'}
        )
    ],style= {'position':'relative', 'fontFamily': 'Cabin', 'top':'-90px','left':'13.5vw','width':'63vw','height':'11.5vw','borderRadius': '15px', 'boxShadow': '0px 4px 20px rgba(0, 0, 0, 0.25)'}),

html.Div([
    dcc.Graph(id='graph-content', style={'position': 'relative', 'left': '0vw', 'width': '45vw','height': '65vh', 'fontFamily': 'Cabin',
                                          'boxShadow': '0px 4px 20px rgba(0, 0, 0, 0.15)', 'borderRadius': '10px'}),
], style={'fontFamily': 'Cabin', 'fontStyle': 'normal', 'color': '#000000', 'backgroundColor': '#F6F7FB', 
            'position': 'relative', 'width': '40vw', 'height': '50vh', 'left': '5.0vw','top': '5vh', 'background': '#FFFFFF', 'borderRadius': '10px'}),

html.Div([
    dcc.Graph(id='goalscorers-chart', style={'position': 'relative', 'left': '0vw', 'width': '40vw','height': '65vh', 'fontFamily': 'Cabin','boxShadow': '0px 4px 20px rgba(0, 0, 0, 0.15)', 'borderRadius': '10px'}),
],style={'fontFamily': 'Cabin', 'fontStyle': 'normal', 'color': '#000000', 'backgroundColor': '#F6F7FB', 
            'position': 'relative', 'width': '30vw', 'height': '50vh', 'left': '55vw','top': '-45vh', 'background': '#FFFFFF'}),


html.Div([
    dcc.Graph(id='results-chart', style={'position': 'relative', 'left': '0vw', 'width': '40vw','height': '65vh', 'fontFamily': 'Cabin','boxShadow': '0px 4px 20px rgba(0, 0, 0, 0.15)', 'borderRadius': '10px'}),
],style={'fontFamily': 'Cabin', 'fontStyle': 'normal', 'color': '#000000', 'backgroundColor': '#F6F7FB', 
            'position': 'relative', 'width': '30vw', 'height': '50vh', 'left': '55vw','top': '60vh', 'background': '#FFFFFF'}),



html.Div([
    dcc.Graph(id='overall-goals', style={'position': 'relative', 'left': '0vw', 'width': '45vw','height': '65vh', 'fontFamily': 'Cabin','boxShadow': '0px 4px 20px rgba(0, 0, 0, 0.15)', 'borderRadius': '10px'}),
],style={'fontFamily': 'Cabin', 'fontStyle': 'normal', 'color': '#000000', 'backgroundColor': '#F6F7FB', 
            'position': 'relative', 'width': '30vw', 'height': '50vh', 'left': '5vw','top': '-65vh', 'background': '#FFFFFF'}),



html.Div([
    dcc.Graph(id='minutes-goals', style={'position': 'relative', 'left': '0vw', 'width': '40vw','height': '65vh', 'fontFamily': 'Cabin','boxShadow': '0px 4px 20px rgba(0, 0, 0, 0.15)', 'borderRadius': '10px'}),
],style={'fontFamily': 'Cabin', 'fontStyle': 'normal', 'color': '#000000', 'backgroundColor': '#F6F7FB', 
            'position': 'relative', 'width': '30vw', 'height': '50vh', 'left': '55vw','top': '-115vh', 'background': '#FFFFFF'}),

html.Div([
    dcc.Graph(id='shirt-goals', style={'position': 'relative', 'left': '0vw', 'width': '45vw','height': '65vh', 'fontFamily': 'Cabin','boxShadow': '0px 4px 20px rgba(0, 0, 0, 0.15)', 'borderRadius': '10px'}),
],style={'fontFamily': 'Cabin', 'fontStyle': 'normal', 'color': '#000000', 'backgroundColor': '#F6F7FB', 
            'position': 'relative', 'width': '30vw', 'height': '50vh', 'left': '5vw','top': '-90vh', 'background': '#FFFFFF'}),


    html.Div(
        html.A('Back to Home', href='/', style={'position': 'relative', 'width': '2vw', 'height': '3.5vh', 'top': '2vh', 'rotate': '180deg', 'background': '#000000', 'borderRadius': '7px', 'boxShadow': '0px 4px 20px rgba(0, 0, 0, 0.15)', 'left':'-9vw'}),
        style={'position': 'relative'}
    ),
])

# Define callback to update the team dropdown options when a gender is selected
@callback(
    Output('team-dropdown', 'options'),
    [Input('gender-dropdown', 'value')],
)
def update_team_options(selected_gender):
    if selected_gender == 'Men':
        return [{'label': team, 'value': team} for team in men_teams]
    elif selected_gender == 'Women':
        return [{'label': team, 'value': team} for team in women_teams]


def image_to_base64(image_path):
    with open(image_path, 'rb') as f:
        image_bytes = f.read()
        base64_encoded = base64.b64encode(image_bytes).decode('utf-8')
    return base64_encoded

@callback(
    Output('cups-img2', 'src'),
    [Input('gender-dropdown', 'value')]
)

def update_history_image(selected_gender):
    ic_world_cup_base64 = image_to_base64(image_path1)
    ic_world_cup_base64_w = image_to_base64(image_path3)
    
    if selected_gender == 'Men':
        return f"data:image/png;base64,{ic_world_cup_base64}"
    else:
        return f"data:image/png;base64,{ic_world_cup_base64_w}"


# Define callback to update the graphs when a team is selected
@callback(
    [Output('graph-content', 'figure'), Output('goalscorers-chart', 'figure'), Output('results-chart', 'figure'),Output('overall-goals','figure'),Output('minutes-goals','figure'),Output('shirt-goals','figure')],
    [Input('team-dropdown', 'value'), Input('gender-dropdown', 'value')]
)

def update_graph(selected_team, selected_gender):
    if selected_gender == 'Men':
        selected_goals = df_goals_man[['Year', selected_team]].dropna()
        selected_matches = df_matches_man[['Year', selected_team]].dropna()
        selected_goalscorers = df_man_goalscorers[['Player', selected_team]].dropna()
        results = df_man_results[['Result',selected_team]]
        overall_goals = df_overall_man_goals[['Goals',selected_team]]
        minutes_goals = df_man_goals_minute[['Minute',selected_team]].dropna()
        order_minutes_goals = minutes_goals.sort_values(by='Minute', ascending=True)
        shirt_goals = df_man_shirts[['Shirt',selected_team]].dropna()
        order_shirt_goals = shirt_goals.sort_values(by='Shirt',ascending=True)
        
    elif selected_gender == 'Women':
        selected_goals = df_goals_women[['Year', selected_team]].dropna()
        selected_matches = df_matches_women[['Year', selected_team]].dropna()
        selected_goalscorers = df_women_goalscorers[['Player', selected_team]].dropna()
        results = df_women_results[['Result',selected_team]]
        overall_goals = df_overall_women_goals[['Goals',selected_team]]
        minutes_goals = df_women_goals_minute[['Minute',selected_team]].dropna()
        order_minutes_goals = minutes_goals.sort_values(by='Minute', ascending=True)
        shirt_goals = df_women_shirts[['Shirt',selected_team]].dropna()
        order_shirt_goals = shirt_goals.sort_values(by='Shirt',ascending=True)
    
    # Sort the DataFrame by descending value
    selected_goalscorers = selected_goalscorers.sort_values(by=selected_team, ascending=False)
    
    # Take the top 10 goalscorers
    top10_goalscorers = selected_goalscorers.head(10)
    
    # Create line graphs for goals and matches
    fig1 = go.Figure()
    fig1.add_trace(go.Scatter(x=selected_matches['Year'], y=selected_matches[selected_team], mode='lines', name=f'{selected_team} matches'))
    fig1.add_trace(go.Scatter(x=selected_goals['Year'], y=selected_goals[selected_team], mode='lines', name=f'{selected_team} goals'))
    
    # Update layout of the main graph
    fig1.update_layout(
    title={
        'text': f'Goals and matches over the years for {selected_team} in the World Cup',
        'font': {
            'size': 15  # Adjust the size value as needed
        }
    },
    xaxis_title='Year',
)
    
    # Create the goalscorers chart
    fig_goalscorers = px.bar(top10_goalscorers, x='Player', y=selected_team, title=f'Top 10 Goalscorers for {selected_team} ({selected_gender})')

    fig_goalscorers.update_layout(
        yaxis_title='Goals',
    )
    colors = ['Green','Red','Yellow']

    fig_results = px.pie(results,values=results[selected_team], names=results['Result'], title=f'Match Results for {selected_team} ({selected_gender})')

    fig_results.update_traces(
        marker=dict(colors=colors)
    )

    fig_results.update_layout(
    )

    fig_overall_goals = px.bar(overall_goals,x='Goals',y=selected_team)

    fig_overall_goals.update_layout(
        xaxis_title='',
        yaxis_title='Goals',
        title = 'Scored vs Conceded Goals'
    )

    fig_overall_minutes = px.line(order_minutes_goals,x='Minute',y=selected_team, title='Total Goals in every game minute')



    fig_shirt_goals = px.bar(order_shirt_goals,x='Shirt',y=selected_team,title='Goals Count Per Shirt Number')

    return fig1, fig_goalscorers, fig_results, fig_overall_goals, fig_overall_minutes, fig_shirt_goals

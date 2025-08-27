import os
import pandas as pd
import PIL.Image
import plotly.graph_objs as go
import dash
from dash import html, dcc, callback, Output, Input
import plotly.express as px
from PIL import Image
import base64

# Register the layout with Dash
dash.register_page(__name__, path='/tournaments')
# Load World Cup goals and matches data
a = os.getcwd()

df_worldcup_holders_men = pd.read_csv(a+'/dataframes/worldcup_holders_men.csv')
df_worldcup_hosts_men =  pd.read_csv(a+'/dataframes/country_host_men.csv')
df_worldcup_timeline_men = pd.read_csv(a+'/dataframes/wc_timeline.csv')
df_worldcup_venues_men = pd.read_csv(a+'/dataframes/venues_cities_men.csv')
df_worldcup_matches_count_men = pd.read_csv(a+'/dataframes/wc_matches_count.csv')
df_worldcup_total_goals_count_evo_men = pd.read_csv(a+'/dataframes/wc_total_goals.csv')
df_worldcup_total_goals_per_min_men = pd.read_csv(a+'/dataframes/wc_total_goals_per_min.csv')
df_worldcup_most_attended_men = pd.read_csv(a+'/dataframes/wc_most_attended_matches.csv')
df_worldcup_total_awards_men = pd.read_csv(a+'/dataframes/total_awards_per_country.csv')
df_worldcup_award_winners_men = pd.read_csv(a+'/dataframes/award_winners_mens_wc.csv')
df_worldcup_age_perf_men = pd.read_csv(a+'/dataframes/boxplot_age_mens_wc.csv')
df_worldcup_top_goals_team_men = pd.read_csv(a+'/dataframes/top_countries_goals_mens_wc.csv')
df_worldcup_top_scorers_men  = pd.read_csv(a+'/dataframes/top_scorers_mens_wc.csv')

df_worldcup_holders_women = pd.read_csv(a+'/dataframes/worldcup_holders_women.csv')
df_worldcup_hosts_women =  pd.read_csv(a+'/dataframes/country_host_women.csv')
df_worldcup_timeline_women = pd.read_csv(a+'/dataframes/wc_timeline_women.csv')
df_worldcup_venues_women = pd.read_csv(a+'/dataframes/venues_cities_women.csv')
df_worldcup_matches_count_women = pd.read_csv(a+'/dataframes/wc_matches_count_women.csv')
df_worldcup_total_goals_count_evo_women = pd.read_csv(a+'/dataframes/wc_total_goals_women.csv')
df_worldcup_total_goals_per_min_women = pd.read_csv(a+'/dataframes/wc_total_goals_per_min_women.csv')
df_worldcup_most_attended_women = pd.read_csv(a+'/dataframes/wc_most_attended_matches_women.csv')
df_worldcup_total_awards_women = pd.read_csv(a+'/dataframes/total_awards_per_country_womens.csv')
df_worldcup_award_winners_women = pd.read_csv(a+'/dataframes/award_winners_womens_wc.csv')
df_worldcup_age_perf_women = pd.read_csv(a+'/dataframes/boxplot_age_womens_wc.csv')
df_worldcup_top_goals_team_women = pd.read_csv(a+'/dataframes/top_countries_goals_womens_wc.csv')
df_worldcup_top_scorers_women  = pd.read_csv(a+'/dataframes/top_scorers_womens_wc.csv')




image_path1 = os.path.abspath(a+'/components/ic_world_cup.png')
pil_cup = PIL.Image.open(image_path1)

image_path3 = os.path.abspath(a+'/components/cupw.png')
w_cup = PIL.Image.open(image_path3)

image_path = os.path.abspath(a+'/components/tournaments.png')
tournament_img = PIL.Image.open(image_path)

image_path = os.path.abspath(a+'/components/teams.png')
teams_img = PIL.Image.open(image_path)

image_path2 = os.path.abspath(a+'/components/history.png')
history_img  = PIL.Image.open(image_path2)

image_path4 = os.path.abspath(a+'/components/history_w.png')
history_w_img  = PIL.Image.open(image_path4)

image_path = os.path.abspath(a+'/components/cups.png')
cups_img = PIL.Image.open(image_path)

image_path =os.path.abspath(a+'/components/about5.png')
about_img =  PIL.Image.open(image_path)

# Define the layout of the app
layout = html.Div([
    html.Div([
        html.A(html.Img(id='cups-img1', style={'width': '10.5vw', 'height': '17.5vh','marginRight': '125px','boxShadow': '0px 10px 20px rgba(0, 0, 0, 0.30)','borderRadius': '20px'}),  href='/'),
        html.Img(id='history-img1', style={'width': '45vw', 'height': '20vh','marginRight': '10px','boxShadow': '0px 5px 10px rgba(0, 0, 0, 0.15)','borderRadius': '20px'}),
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
        # Left section with images
        html.Div([
            html.A(html.Img(src=tournament_img, style={'width': '11vw', 'height': '5vh', 'boxShadow': '0px 10px 20px rgba(0, 0, 0, 0.30)', 'borderRadius': '20px', 'marginBottom': '10px'}), href='/tournaments'),
            html.A(html.Img(src=teams_img, style={'width': '11vw', 'height': '5vh', 'boxShadow': '0px 10px 20px rgba(0, 0, 0, 0.30)', 'borderRadius': '20px', 'marginBottom': '10px'}), href='/teams'),
            html.Img(src=about_img, style={'width': '11vw', 'height': '5vh', 'boxShadow': '0px 10px 20px rgba(0, 0, 0, 0.30)', 'borderRadius': '20px', 'marginBottom': '10px'}),
        ], style={'display': 'flex', 'flexDirection': 'column', 'marginRight': '20px', 'marginBottom': '20px'}),  # Add margin here
    
        # Right section with message box and dropdown
        html.Div([
            html.Div([
                html.P("Select either the men's or women's tournament from the dropdown menu to explore key insights and statistics specific to each competition. Gain valuable information about teams' performance, match outcomes, and top performers in the chosen tournament. Dive into the world of football and uncover intriguing facts about your favorite tournaments.\n", style={'fontFamily': 'Cabin'}),
                dcc.Dropdown(
                    id='gender-dropdown',
                    options=[{'label': 'Men', 'value': 'Men'}, {'label': 'Women', 'value': 'Women'}],
                    clearable=False,
                    value='Men',  # Default value
                    style={'width': '150px', 'borderRadius': '15px'}
                ),
            ], style={'boxShadow': '0px 10px 20px rgba(0, 0, 0, 0.30)', 'borderRadius': '20px', 'padding': '10px'}),
        ]),
    ], style={'display': 'flex', 'alignItems': 'center', 'margin': 'auto', 'borderRadius': '20px', 'marginBottom': '20px'}),


    html.Div([
    dcc.Graph(id='world-cup-holders', style={'position': 'relative', 'left': '0vw', 'width': '50vw','height': '65vh', 'fontFamily': 'Cabin',
                                          'boxShadow': '0px 4px 20px rgba(0, 0, 0, 0.15)', 'borderRadius': '10px'}),
    ],style={'fontFamily': 'Cabin', 'fontStyle': 'normal', 'color': '#000000', 'backgroundColor': '#F6F7FB', 
            'position': 'relative', 'width': '30vw', 'height': '50vh', 'left': '0.5vw','top': '5vh', 'background': '#FFFFFF', 'borderRadius': '10px'}),

    html.Div([
    dcc.Graph(id='world-cup-hosted', style={'position': 'relative', 'left': '0vw', 'width': '45vw','height': '65vh', 'fontFamily': 'Cabin','boxShadow': '0px 4px 20px rgba(0, 0, 0, 0.15)', 'borderRadius': '10px'}),
    ],style={'fontFamily': 'Cabin', 'fontStyle': 'normal', 'color': '#000000', 'backgroundColor': '#F6F7FB', 
            'position': 'relative', 'width': '30vw', 'height': '50vh', 'left': '52.5vw','top': '-45vh', 'background': '#FFFFFF'}),

    html.Div([
    dcc.Graph(id='world-cup-timeline', style={'position': 'relative', 'left': '0vw', 'width': '45vw','height': '84vh', 'fontFamily': 'Cabin','boxShadow': '0px 4px 20px rgba(0, 0, 0, 0.15)', 'borderRadius': '10px'}),
    ],style={'fontFamily': 'Cabin', 'fontStyle': 'normal', 'color': '#000000', 'backgroundColor': '#F6F7FB', 
            'position': 'relative', 'width': '30vw', 'height': '50vh', 'left': '52.5vw','top': '-15vh', 'background': '#FFFFFF'}),

    html.Div([
    dcc.Graph(id='world-cup-venues', style={'position': 'relative', 'left': '-2vw', 'width': '50vw','height': '84.5vh', 'fontFamily': 'Cabin','boxShadow': '0px 4px 20px rgba(0, 0, 0, 0.15)', 'borderRadius': '10px'}),
    ],style={'fontFamily': 'Cabin', 'fontStyle': 'normal', 'color': '#000000', 'backgroundColor': '#F6F7FB', 
            'position': 'relative', 'width': '30vw', 'height': '50vh', 'left': '2.5vw','top': '-65vh', 'background': '#FFFFFF'}),

    html.Div([
    dcc.Graph(id='world-cup-matches-count', style={'position': 'relative', 'left': '0vw', 'width': '45vw','height': '85vh', 'fontFamily': 'Cabin','boxShadow': '0px 4px 20px rgba(0, 0, 0, 0.15)', 'borderRadius': '10px'}),
    ],style={'fontFamily': 'Cabin', 'fontStyle': 'normal', 'color': '#000000', 'backgroundColor': '#F6F7FB', 
            'position': 'relative', 'width': '10vw', 'height': '50vh', 'left': '52.5vw','top': '-20vh', 'background': '#FFFFFF'}),

    html.Div([
    dcc.Graph(id='world-cup-most-attended', style={'position': 'relative', 'left': '-2vw', 'width': '50vw','height': '85vh', 'fontFamily': 'Cabin','boxShadow': '0px 4px 20px rgba(0, 0, 0, 0.15)', 'borderRadius': '10px'}),
    ],style={'fontFamily': 'Cabin', 'fontStyle': 'normal', 'color': '#000000', 'backgroundColor': '#F6F7FB', 
            'position': 'relative', 'width': '30vw', 'height': '50vh', 'left': '2.5vw','top': '-70vh', 'background': '#FFFFFF'}),
    
    html.Div([
    dcc.Graph(id='world-cup-total-goals-per-min', style={'position': 'relative', 'left': '0vw', 'width': '45vw','height': '85vh', 'fontFamily': 'Cabin','boxShadow': '0px 4px 20px rgba(0, 0, 0, 0.15)', 'borderRadius': '10px'}),
    ],style={'fontFamily': 'Cabin', 'fontStyle': 'normal', 'color': '#000000', 'backgroundColor': '#F6F7FB', 
            'position': 'relative', 'width': '10vw', 'height': '50vh', 'left': '52.5vw','top': '-25vh', 'background': '#FFFFFF'}),

    html.Div([
    dcc.Graph(id='world-cup-total-goals-evo', style={'position': 'relative', 'left': '-2vw', 'width': '50vw','height': '85vh', 'fontFamily': 'Cabin','boxShadow': '0px 4px 20px rgba(0, 0, 0, 0.15)', 'borderRadius': '10px'}),
    ],style={'fontFamily': 'Cabin', 'fontStyle': 'normal', 'color': '#000000', 'backgroundColor': '#F6F7FB', 
            'position': 'relative', 'width': '30vw', 'height': '50vh', 'left': '2.5vw','top': '-75vh', 'background': '#FFFFFF'}),

    html.Div([
    dcc.Graph(id='world-cup-boxplot', style={'position': 'relative', 'left': '0vw', 'width': '50vw','height': '70vh', 'fontFamily': 'Cabin','boxShadow': '0px 4px 20px rgba(0, 0, 0, 0.15)', 'borderRadius': '10px'}),
    ],style={'fontFamily': 'Cabin', 'fontStyle': 'normal', 'color': '#000000', 'backgroundColor': '#F6F7FB', 
            'position': 'relative', 'width': '70vw', 'height': '120vh', 'left': '0.5vw','top': '-30vh', 'background': '#FFFFFF'}),

    html.Div([
    dcc.Graph(id='world-cup-most-awards', style={'position': 'relative', 'left': '-2.5vw', 'width': '45vw','height': '70vh', 'fontFamily': 'Cabin','boxShadow': '0px 4px 20px rgba(0, 0, 0, 0.15)', 'borderRadius': '10px'}),
    ],style={'fontFamily': 'Cabin', 'fontStyle': 'normal', 'color': '#000000', 'backgroundColor': '#F6F7FB', 
            'position': 'relative', 'width': '30vw', 'height': '50vh', 'left': '55vw','top': '-150vh', 'background': '#FFFFFF'}),

    html.Div([
    dcc.Graph(id='world-cup-top-teams-goals', style={'position': 'relative', 'left': '0vw', 'width': '50vw','height': '90vh', 'fontFamily': 'Cabin','boxShadow': '0px 4px 20px rgba(0, 0, 0, 0.15)', 'borderRadius': '10px'}),
    ],style={'fontFamily': 'Cabin', 'fontStyle': 'normal', 'color': '#000000', 'backgroundColor': '#F6F7FB', 
            'position': 'relative', 'width': '70vw', 'height': '190vh', 'left': '0.5vw','top': '-120vh', 'background': '#FFFFFF'}),

    html.Div([
    dcc.Graph(id='world-cup-top-scorers', style={'position': 'relative', 'left': '-2.5vw', 'width': '45vw','height': '90vh', 'fontFamily': 'Cabin','boxShadow': '0px 4px 20px rgba(0, 0, 0, 0.15)', 'borderRadius': '10px'}),
    ],style={'fontFamily': 'Cabin', 'fontStyle': 'normal', 'color': '#000000', 'backgroundColor': '#F6F7FB', 
            'position': 'relative', 'width': '30vw', 'height': '50vh', 'left': '55vw','top': '-310vh', 'background': '#FFFFFF'}),

    html.Div(
        html.A('Back to Top', href='#', style={'width': '2vw', 'height': '3.5vh', 'text-decoration': 'none'}),
        id='back-to-top-container',
        style={'position': 'fixed', 'bottom': '10px', 'right': '10px'}  # Adjust position as needed
    ),

    # JavaScript to handle scrolling behavior
    html.Script('''
        document.addEventListener('DOMContentLoaded', function() {
            document.getElementById('back-to-top-container').addEventListener('click', function() {
                window.scrollTo({top: 0, behavior: 'smooth'});
            });
        });
    ''')
])


def image_to_base64(image_path):
    with open(image_path, 'rb') as f:
        image_bytes = f.read()
        base64_encoded = base64.b64encode(image_bytes).decode('utf-8')
    return base64_encoded

# Callback to update the history image based on dropdown value
@callback(
    Output('cups-img1', 'src'),
    Output('history-img1', 'src'),
    [Input('gender-dropdown', 'value')]
)

def update_history_image(selected_gender):
    ic_world_cup_base64 = image_to_base64(image_path1)
    history_base64 = image_to_base64(image_path2)
    ic_world_cup_base64_w = image_to_base64(image_path3)
    history_base64_w = image_to_base64(image_path4)
   
    if selected_gender == 'Men':
        return f"data:image/png;base64,{ic_world_cup_base64}", f"data:image/png;base64,{history_base64}"
    else:
        return f"data:image/png;base64,{ic_world_cup_base64_w}", f"data:image/png;base64,{history_base64_w}"

# Define callback to update the graphs when a team is selected
@callback(
    Output('world-cup-holders', 'figure'),
    Output('world-cup-hosted','figure'),
    Output('world-cup-timeline','figure'),
    Output('world-cup-venues', 'figure'),
    Output('world-cup-matches-count', 'figure'),
    Output('world-cup-total-goals-evo', 'figure'),
    Output('world-cup-total-goals-per-min', 'figure'),
    Output('world-cup-most-attended', 'figure'),
    Output('world-cup-most-awards', 'figure'),
    Output('world-cup-boxplot', 'figure'),
    Output('world-cup-top-teams-goals', 'figure'),
    Output('world-cup-top-scorers', 'figure'),
    [Input('gender-dropdown', 'value')]
)
def update_graph(selected_gender):
    if selected_gender == 'Men':
        world_cup_holder = df_worldcup_holders_men
        world_cup_hosted = df_worldcup_hosts_men
        world_cup_timeline = df_worldcup_timeline_men
        world_cup_venues = df_worldcup_venues_men
        world_cup_matches_count =  df_worldcup_matches_count_men
        world_cup_total_goals_evo =df_worldcup_total_goals_count_evo_men
        world_cup_total_goals_per_min =  df_worldcup_total_goals_per_min_men
        world_cup_most_attended =  df_worldcup_most_attended_men
        world_cup_total_awards = df_worldcup_total_awards_men
        world_cup_award_winner = df_worldcup_award_winners_men
        world_cup_boxplot_age = df_worldcup_age_perf_men
        wc_top_goal_teams = df_worldcup_top_goals_team_men
        wc_top_scorers = df_worldcup_top_scorers_men
    elif selected_gender == 'Women':
        # Define selected_goals based on your data
        world_cup_holder = df_worldcup_holders_women
        world_cup_hosted = df_worldcup_hosts_women
        world_cup_timeline = df_worldcup_timeline_women
        world_cup_venues = df_worldcup_venues_women
        world_cup_matches_count =  df_worldcup_matches_count_women
        world_cup_total_goals_evo =df_worldcup_total_goals_count_evo_women
        world_cup_total_goals_per_min =  df_worldcup_total_goals_per_min_women
        world_cup_most_attended =  df_worldcup_most_attended_women
        world_cup_total_awards = df_worldcup_total_awards_women
        world_cup_award_winner = df_worldcup_award_winners_women
        world_cup_boxplot_age = df_worldcup_age_perf_women
        wc_top_goal_teams = df_worldcup_top_goals_team_women
        wc_top_scorers = df_worldcup_top_scorers_women
    
    if selected_gender == 'Men':
        # Creating the initial data for the first year
        data_holder = [go.Bar(x=[''] * len(world_cup_holder[world_cup_holder['year'] == '1930']['team_name']),
                    y=[0] * len(world_cup_holder[world_cup_holder['year'] == '1930']['team_name']),
                    name='1930',
                    marker=dict(color='skyblue'))]

        # Layout settings
        layout_holder = go.Layout(
            title='FIFA Men\'s World Cup Winners Over the Years',
            xaxis=dict(title='Country'),
            yaxis=dict(title='Number of Wins'),
            sliders=[{
            'active': 0,
            'currentvalue': {'prefix': 'Year: '},
            'steps': [
                {'label': str(frame), 'method': 'animate', 'args': [[str(frame)], {'frame': {'duration': 500, 'redraw': True}, 'mode': 'immediate'}]} 
                for frame in world_cup_holder['year'].unique()
            ],
            'x': 0.1,
            'len': 0.8,
        }],

            annotations=[dict(
                x=0.95,
                y=0.95,
                xref='paper',
                yref='paper',
                showarrow=False,
                text = ' ',
            )]
        )

        # Frames for animation
        frames = []
        for year, group in world_cup_holder.groupby('year'):
            winners_so_far = world_cup_holder[world_cup_holder['year'] <= year].groupby('team_name')['wins'].sum()
            winners_so_far = winners_so_far.sort_values(ascending=False)  # Sort by number of wins in descending order
            frames.append(go.Frame(data=[go.Bar(x=winners_so_far.index,
                                                y=winners_so_far.values,
                                                name=str(year),
                                                marker=dict(color='skyblue'))
                                        ],
                                name=str(year)))

        fig_holder = go.Figure(data=data_holder, layout=layout_holder, frames=frames)

        # Add play and pause buttons on the left
        fig_holder.update_layout(
            updatemenus=[
                dict(
                    type='buttons',
                    buttons=[
                        dict(label='Play',
                            method='animate',
                            args=[None, dict(frame=dict(duration=500, redraw=True), fromcurrent=True)]),
                        dict(label='Pause',
                            method='animate',
                            args=[[None], dict(frame=dict(duration=0, redraw=False), mode='immediate')])
                    ],
                    showactive=False,
                    x=-0.10,
                    xanchor='left',
                    y=-0.10,
                    yanchor='top'
                )
            ]
        )

        # Create sunburst chart
        fig_hosters = px.sunburst(world_cup_hosted, path=['region', 'team_name'], values='count',
                        title='World Cup Hosts by Region',color_discrete_sequence=px.colors.qualitative.Pastel,
                        hover_data={'years_hosted': True, 'region': False, 'team_name': False})

        fig_hosters.update_layout(title_font_size=24)


        # Create timeline graph
        arbitrary_year = 2000
        fig_timeline = go.Figure()

        # Define a color scheme for the lines
        colors_timeline = ['rgb(31, 119, 180)', 'rgb(255, 127, 14)', 'rgb(44, 160, 44)', 'rgb(214, 39, 40)', 
                'rgb(148, 103, 189)', 'rgb(140, 86, 75)', 'rgb(227, 119, 194)', 'rgb(127, 127, 127)', 
                'rgb(188, 189, 34)', 'rgb(23, 190, 207)']

        # Add scatter trace for each tournament
        for idx, tournament in enumerate(world_cup_timeline['Tournament'].unique()):
            tournament_data = world_cup_timeline[world_cup_timeline['Tournament'] == tournament]
            # Create a line trace for the tournament duration with custom color
            fig_timeline.add_trace(go.Scatter(x=tournament_data['Date'], y=[tournament] * len(tournament_data),
                                    mode='lines', name=tournament,
                                    line=dict(width=2.25, color=colors_timeline[idx % len(colors_timeline)])))

        # Customize layout with range slider
        fig_timeline.update_layout(title='World Cup duration throughout the years',
                        xaxis=dict(title='Interval', showgrid=True, type='date',
                                    range=[pd.Timestamp(f'{arbitrary_year}-01-01'), pd.Timestamp(f'{arbitrary_year}-12-31')],
                                    tickformat='%b %d',
                                    rangeselector=dict(
                                        buttons=[],
                                    ),
                                    rangeslider=dict(visible=True, thickness=0.08)),
                        yaxis=dict(title='Edition', showgrid=True),
                        height=600)
        
        # Create the bar plot with a custom color scheme
        fig_venues = px.bar(world_cup_venues, x='Tournament', y=['Venues', 'Cities'], 
                    title='Number of Venues and Cities per World Cup Edition',
                    labels={'value': 'Count', 'Tournament': 'World Cup Edition', 'variable': 'Count Type'},
                    barmode='group',
                    color_discrete_sequence=['#1f77b4', '#ff7f0e'])  # Custom color scheme

        # Create the bar plot
        fig_match_count = go.Figure()
        # Add bar trace for total matches count per edition
        fig_match_count.add_trace(go.Bar(x=world_cup_matches_count['tournament_name'],
                            y=world_cup_matches_count['count_matches'],
                            text=world_cup_matches_count['count_matches'],
                            textposition='auto',
                            marker_color='skyblue'))

        # Customize layout
        fig_match_count.update_layout(title='Total Matches Count in Each Edition of the FIFA Men\'s World Cup',
                        xaxis=dict(title='Edition'),
                        yaxis=dict(title='Total Matches'),
                        height=600)
        
        fig_goals_evo = go.Figure()

        # Add a line trace for total goals per edition
        fig_goals_evo.add_trace(go.Scatter(x=world_cup_total_goals_evo['year'],
                                y=world_cup_total_goals_evo['goal_id'],
                                mode='lines+markers',
                                marker=dict(color='skyblue'),
                                name='Total Goals'))

        # Customize layout
        fig_goals_evo.update_layout(title='Evolution of Total Goal Count in FIFA Men\'s World Cup Editions',
                        xaxis=dict(title='Year'),
                        yaxis=dict(title='Total Goals'),
                        height=600)
        
        labels_per_min = [f"Minute= {minute}, Goals Count = {count}" for minute, count in zip(world_cup_total_goals_per_min['match_minute'], world_cup_total_goals_per_min['goal_id'])]


        fig_total_goals_per_min = go.Figure()
        # Add a line trace for total goals per minute
        fig_total_goals_per_min.add_trace(go.Scatter(x=world_cup_total_goals_per_min['match_minute'],
                                y=world_cup_total_goals_per_min['goal_id'],
                                mode='lines+markers',
                                line=dict(color='skyblue', width=2),
                                name='Total Goals',
                                text=labels_per_min,
                                hoverinfo='text'))

        # Customize layout
        fig_total_goals_per_min.update_layout(title='Total Goal Count per Minute of Game',
                        xaxis=dict(title='Minute'),
                        yaxis=dict(title='Goal Count'),
                        height=600)
        
        fig_most_attended = go.Figure()
        # Add bar trace for most attended match in each edition
        fig_most_attended.add_trace(go.Bar(y=world_cup_most_attended['Year'],
                            x=world_cup_most_attended['Number'],
                            text=world_cup_most_attended['Game(s)'],
                            textposition='outside',
                            orientation='h',
                            marker_color='skyblue'))

        # Customize layout
        fig_most_attended.update_layout(title='Most Attended Match in Each Edition of the FIFA Men\'s World Cup',
                        xaxis=dict(title='Stadium Attendance'),
                        yaxis=dict(title='Year'),
                        height=600)
        
            # Create bar graph for countries with most awards total
        fig_awards = go.Figure()

        # Add traces for each award category
        for award_category in world_cup_award_winner['award_name'].unique():
            data =  world_cup_award_winner[world_cup_award_winner['award_name'] == award_category]
            top_countries = data.groupby('team_name')['Awards'].sum().reset_index().sort_values(by='Awards', ascending=False).head(10)
            fig_awards.add_trace(go.Bar(x=top_countries['team_name'], y=top_countries['Awards'], name=award_category, visible=False, marker_color='skyblue'))

        # Add trace for total awards
        total_awards = world_cup_total_awards.set_index('team_name')['Total Awards']
        fig_awards.add_trace(go.Bar(x=total_awards.index, y=total_awards, name='All', visible=False, marker_color='skyblue'))

        # Add dropdown menu
        buttons = [{'label': 'All',
                    'method': 'update',
                    'args': [{'visible': [False] * (len(fig_awards.data) - 1) + [True]}, {'title': 'Total Awards every Country has won'}]}]
        for i, award_category in enumerate( world_cup_award_winner['award_name'].unique()):
            button = dict(label=award_category,
                        method='update',
                        args=[{'visible': [award_category == trace.name for trace in fig_awards.data[:-1]] + [False]},
                                {'title': f'Top Countries with Most Awards for {award_category}'}])
            buttons.append(button)

        fig_awards.update_layout(
            updatemenus=[{'buttons': buttons, 'direction': 'down', 'showactive': True, 'x': 0.75, 'xanchor': 'left', 'y': 1.25, 'yanchor': 'top'}],
            plot_bgcolor='rgb(240, 240, 240)'
        )

        # Update layout
        fig_awards.update_layout(title='Top Countries with Most Awards by Category',
                        xaxis=dict(title='Country'),
                        yaxis=dict(title='Total Awards'))
        
        # Convert 'stage_name_x' column to a regular object dtype
        world_cup_boxplot_age['stage_name_x'] = world_cup_boxplot_age['stage_name_x'].astype('object')

        # Create the box plot
        fig_boxplot = px.box(data_frame=world_cup_boxplot_age, y='age', x='team_name', color='stage_name_x',
                    animation_frame='tournament_id',
                    labels=dict(placement='Placement', age='Player age', nation='Nation', team_name='Team name'),
                    category_orders=dict(placement=['group stage', 'round of 16', 'quarter-finals',
                                                    'semi-finals', 'third-place match', 'finals']))    

        # Update title
        fig_boxplot.update_layout(title="Team age and performance")

        # Change zoom
        fig_boxplot.update_layout(xaxis=dict(type='category', categoryorder='category ascending'))

        # Update legend name
        fig_boxplot.update_layout(legend_title_text='Placement')

        # Adjust zoom
        fig_boxplot.update_layout(xaxis=dict(type='category', categoryorder='category ascending', 
                                    tickfont=dict(size=10), tickmode='linear', tickangle=-45))
        
        fig_top_country_goals = go.Figure()

        # Add a bar trace for top 20 teams
        fig_top_country_goals.add_trace(go.Bar(x=wc_top_goal_teams['team_name'],
                            y=wc_top_goal_teams['goal_id'],
                            marker=dict(color='skyblue'),
                            name='Top 20 Teams'))

        # Customize layout
        fig_top_country_goals.update_layout(title='Countries Goals in World Cups',
                        xaxis=dict(title='Team'),
                        yaxis=dict(title='Total Goals'),
                        height=600)

        # Define buttons
        buttons_top_country = [
            dict(label='Top 5',
                method='update',
                args=[{'x': [wc_top_goal_teams['team_name'].iloc[:5]],
                        'y': [wc_top_goal_teams['goal_id'].iloc[:5]]}]),
            dict(label='Top 10',
                method='update',
                args=[{'x': [wc_top_goal_teams['team_name'].iloc[:10]],
                        'y': [wc_top_goal_teams['goal_id'].iloc[:10]]}]),
            dict(label='Top 20',
                method='update',
                args=[{'x': [wc_top_goal_teams['team_name']],
                        'y': [wc_top_goal_teams['goal_id']]}])
        ]

        # Update layout with buttons
        fig_top_country_goals.update_layout(updatemenus=[dict(buttons=buttons_top_country,x= 0.65, y= 1.20)])
        
        
        wc_top_scorers = wc_top_scorers.sort_values(by='goal_id', ascending=False)
        fig_top_scorers = go.Figure()
        # Add a bar trace for top scorers
        fig_top_scorers.add_trace(go.Bar(x=wc_top_scorers['player_name'],
                            y=wc_top_scorers['goal_id'],
                            marker=dict(color='skyblue'),
                            name='Top Scorers'))

        # Customize layout
        fig_top_scorers.update_layout(title='Top Scorers',
                        xaxis=dict(title='Player'),
                        yaxis=dict(title='Total Goals'),
                        height=600)


        # Define buttons
        buttons = [
            dict(label='Top 10',
                method='update',
                args=[{'x': [wc_top_scorers['player_name'].iloc[:10]],
                        'y': [wc_top_scorers['goal_id'].iloc[:10]]}]),
            dict(label='Top 20',
                method='update',
                args=[{'x': [wc_top_scorers['player_name'].iloc[:20]],
                        'y': [wc_top_scorers['goal_id'].iloc[:20]]}]),
            dict(label='Top 35',
                method='update',
                args=[{'x': [wc_top_scorers['player_name']],
                        'y': [wc_top_scorers['goal_id']]}])
        ]

        # Update layout with buttons
        fig_top_scorers.update_layout(updatemenus=[dict(buttons=buttons, x= 0.35, y= 1.25)])
    
    elif selected_gender == 'Women':
        # Creating the initial data for the first year
        data_holder = [go.Bar(x=[''] * len(world_cup_holder[world_cup_holder['year'] == '1991']['team_name']),
                    y=[0] * len(world_cup_holder[world_cup_holder['year'] == '1991']['team_name']),
                    name='1991',
                    marker=dict(color='pink'))]

        # Layout settings
        layout_holder = go.Layout(
            title='FIFA Women\'s World Cup Winners Over the Years',
            xaxis=dict(title='Country'),
            yaxis=dict(title='Number of Wins'),
            sliders=[{
            'active': 0,
            'currentvalue': {'prefix': 'Year: '},
            'steps': [
                {'label': str(frame), 'method': 'animate', 'args': [[str(frame)], {'frame': {'duration': 500, 'redraw': True}, 'mode': 'immediate'}]} 
                for frame in world_cup_holder['year'].unique()
            ],
            'x': 0.1,
            'len': 0.8,
        }],

            annotations=[dict(
                x=0.95,
                y=0.95,
                xref='paper',
                yref='paper',
                showarrow=False,
                text = ' ',
            )]
        )

        # Frames for animation
        frames = []
        for year, group in world_cup_holder.groupby('year'):
            winners_so_far = world_cup_holder[world_cup_holder['year'] <= year].groupby('team_name')['wins'].sum()
            winners_so_far = winners_so_far.sort_values(ascending=False)  # Sort by number of wins in descending order
            frames.append(go.Frame(data=[go.Bar(x=winners_so_far.index,
                                                y=winners_so_far.values,
                                                name=str(year),
                                                marker=dict(color='pink'))
                                        ],
                                name=str(year)))

        fig_holder = go.Figure(data=data_holder, layout=layout_holder, frames=frames)

        # Add play and pause buttons on the left
        fig_holder.update_layout(
            updatemenus=[
                dict(
                    type='buttons',
                    buttons=[
                        dict(label='Play',
                            method='animate',
                            args=[None, dict(frame=dict(duration=500, redraw=True), fromcurrent=True)]),
                        dict(label='Pause',
                            method='animate',
                            args=[[None], dict(frame=dict(duration=0, redraw=False), mode='immediate')])
                    ],
                    showactive=False,
                    x=-0.10,
                    xanchor='left',
                    y=-0.10,
                    yanchor='top'
                )
            ]
        )

        # Create sunburst chart
        fig_hosters = px.sunburst(world_cup_hosted, path=['region', 'team_name'], values='count',
                        title='World Cup Hosts by Region',color_discrete_sequence=px.colors.qualitative.Pastel,
                        hover_data={'years_hosted': True, 'region': False, 'team_name': False})

        fig_hosters.update_layout(title_font_size=24)


        # Create timeline graph
        arbitrary_year = 2000
        fig_timeline = go.Figure()

        # Define a color scheme for the lines
        colors_timeline = ['rgb(31, 119, 180)', 'rgb(255, 127, 14)', 'rgb(44, 160, 44)', 'rgb(214, 39, 40)', 
                'rgb(148, 103, 189)', 'rgb(140, 86, 75)', 'rgb(227, 119, 194)', 'rgb(127, 127, 127)', 
                'rgb(188, 189, 34)', 'rgb(23, 190, 207)']

        # Add scatter trace for each tournament
        for idx, tournament in enumerate(world_cup_timeline['Tournament'].unique()):
            tournament_data = world_cup_timeline[world_cup_timeline['Tournament'] == tournament]
            # Create a line trace for the tournament duration with custom color
            fig_timeline.add_trace(go.Scatter(x=tournament_data['Date'], y=[tournament] * len(tournament_data),
                                    mode='lines', name=tournament,
                                    line=dict(width=2.25, color=colors_timeline[idx % len(colors_timeline)])))

        # Customize layout with range slider
        fig_timeline.update_layout(title='World Cup duration throughout the years',
                        xaxis=dict(title='Interval', showgrid=True, type='date',
                                    range=[pd.Timestamp(f'{arbitrary_year}-01-01'), pd.Timestamp(f'{arbitrary_year}-12-31')],
                                    tickformat='%b %d',
                                    rangeselector=dict(
                                        buttons=[],
                                    ),
                                    rangeslider=dict(visible=True, thickness=0.08)),
                        yaxis=dict(title='Edition', showgrid=True),
                        height=600)
        
        # Create the bar plot with a custom color scheme
        fig_venues = px.bar(world_cup_venues, x='Tournament', y=['Venues', 'Cities'], 
                    title='Number of Venues and Cities per World Cup Edition',
                    labels={'value': 'Count', 'Tournament': 'World Cup Edition', 'variable': 'Count Type'},
                    barmode='group',
                    color_discrete_sequence=['#1f77b4', '#ff7f0e'])  # Custom color scheme

        # Create the bar plot
        fig_match_count = go.Figure()
        # Add bar trace for total matches count per edition
        fig_match_count.add_trace(go.Bar(x=world_cup_matches_count['tournament_name'],
                            y=world_cup_matches_count['count_matches'],
                            text=world_cup_matches_count['count_matches'],
                            textposition='auto',
                            marker_color='pink'))

        # Customize layout
        fig_match_count.update_layout(title='Total Matches Count in Each Edition of the FIFA Women\'s World Cup',
                        xaxis=dict(title='Edition'),
                        yaxis=dict(title='Total Matches'),
                        height=600)
        
        fig_goals_evo = go.Figure()

        # Add a line trace for total goals per edition
        fig_goals_evo.add_trace(go.Scatter(x=world_cup_total_goals_evo['year'],
                                y=world_cup_total_goals_evo['goal_id'],
                                mode='lines+markers',
                                marker=dict(color='pink'),
                                name='Total Goals'))

        # Customize layout
        fig_goals_evo.update_layout(title='Evolution of Total Goal Count in FIFA Women\'s World Cup Editions',
                        xaxis=dict(title='Year'),
                        yaxis=dict(title='Total Goals'),
                        height=600)
        
        labels_per_min = [f"Minute= {minute}, Goals Count = {count}" for minute, count in zip(world_cup_total_goals_per_min['match_minute'], world_cup_total_goals_per_min['goal_id'])]


        fig_total_goals_per_min = go.Figure()
        # Add a line trace for total goals per minute
        fig_total_goals_per_min.add_trace(go.Scatter(x=world_cup_total_goals_per_min['match_minute'],
                                y=world_cup_total_goals_per_min['goal_id'],
                                mode='lines+markers',
                                line=dict(color='pink', width=2),
                                name='Total Goals',
                                text=labels_per_min,
                                hoverinfo='text'))

        # Customize layout
        fig_total_goals_per_min.update_layout(title='Total Goal Count per Minute of Game',
                        xaxis=dict(title='Minute'),
                        yaxis=dict(title='Goal Count'),
                        height=600)
        
        fig_most_attended = go.Figure()
        # Add bar trace for most attended match in each edition
        fig_most_attended.add_trace(go.Bar(y=world_cup_most_attended['Year'],
                            x=world_cup_most_attended['Number'],
                            text=world_cup_most_attended['Game(s)'],
                            textposition='outside',
                            orientation='h',
                            marker_color='pink'))

        # Customize layout
        fig_most_attended.update_layout(title='Most Attended Match in Each Edition of the FIFA Men\'s World Cup',
                        xaxis=dict(title='Stadium Attendance'),
                        yaxis=dict(title='Year'),
                        height=600)
        
            # Create bar graph for countries with most awards total
        fig_awards = go.Figure()

        # Add traces for each award category
        for award_category in world_cup_award_winner['award_name'].unique():
            data =  world_cup_award_winner[world_cup_award_winner['award_name'] == award_category]
            top_countries = data.groupby('team_name')['Awards'].sum().reset_index().sort_values(by='Awards', ascending=False).head(10)
            fig_awards.add_trace(go.Bar(x=top_countries['team_name'], y=top_countries['Awards'], name=award_category, visible=False, marker_color='pink'))

        # Add trace for total awards
        total_awards = world_cup_total_awards.set_index('team_name')['Total Awards']
        fig_awards.add_trace(go.Bar(x=total_awards.index, y=total_awards, name='All', visible=False, marker_color='pink'))

        # Add dropdown menu
        buttons = [{'label': 'All',
                    'method': 'update',
                    'args': [{'visible': [False] * (len(fig_awards.data) - 1) + [True]}, {'title': 'Total Awards every Country has won'}]}]
        for i, award_category in enumerate( world_cup_award_winner['award_name'].unique()):
            button = dict(label=award_category,
                        method='update',
                        args=[{'visible': [award_category == trace.name for trace in fig_awards.data[:-1]] + [False]},
                                {'title': f'Top Countries with Most Awards for {award_category}'}])
            buttons.append(button)

        fig_awards.update_layout(
            updatemenus=[{'buttons': buttons, 'direction': 'down', 'showactive': True, 'x': 0.75, 'xanchor': 'left', 'y': 1.25, 'yanchor': 'top'}],
            plot_bgcolor='rgb(240, 240, 240)'
        )

        # Update layout
        fig_awards.update_layout(title='Top Countries with Most Awards by Category',
                        xaxis=dict(title='Country'),
                        yaxis=dict(title='Total Awards'))
        
        # Convert 'stage_name_x' column to a regular object dtype
        world_cup_boxplot_age['stage_name_x'] = world_cup_boxplot_age['stage_name_x'].astype('object')

        # Create the box plot
        fig_boxplot = px.box(data_frame=world_cup_boxplot_age, y='age', x='team_name', color='stage_name_x',
                    animation_frame='tournament_id',
                    labels=dict(placement='Placement', age='Player age', nation='Nation', team_name='Team name'),
                    category_orders=dict(placement=['group stage', 'round of 16', 'quarter-finals',
                                                    'semi-finals', 'third-place match', 'finals']))    

        # Update title
        fig_boxplot.update_layout(title="Team age and performance")

        # Change zoom
        fig_boxplot.update_layout(xaxis=dict(type='category', categoryorder='category ascending'))

        # Update legend name
        fig_boxplot.update_layout(legend_title_text='Placement')

        # Adjust zoom
        fig_boxplot.update_layout(xaxis=dict(type='category', categoryorder='category ascending', 
                                    tickfont=dict(size=10), tickmode='linear', tickangle=-45))
        
        fig_top_country_goals = go.Figure()

        # Add a bar trace for top 20 teams
        fig_top_country_goals.add_trace(go.Bar(x=wc_top_goal_teams['team_name'],
                            y=wc_top_goal_teams['goal_id'],
                            marker=dict(color='pink'),
                            name='Top 20 Teams'))

        # Customize layout
        fig_top_country_goals.update_layout(title='Countries Goals in World Cups',
                        xaxis=dict(title='Team'),
                        yaxis=dict(title='Total Goals'),
                        height=600)

        # Define buttons
        buttons_top_country = [
            dict(label='Top 5',
                method='update',
                args=[{'x': [wc_top_goal_teams['team_name'].iloc[:5]],
                        'y': [wc_top_goal_teams['goal_id'].iloc[:5]]}]),
            dict(label='Top 10',
                method='update',
                args=[{'x': [wc_top_goal_teams['team_name'].iloc[:10]],
                        'y': [wc_top_goal_teams['goal_id'].iloc[:10]]}]),
            dict(label='Top 20',
                method='update',
                args=[{'x': [wc_top_goal_teams['team_name']],
                        'y': [wc_top_goal_teams['goal_id']]}])
        ]

        # Update layout with buttons
        fig_top_country_goals.update_layout(updatemenus=[dict(buttons=buttons_top_country,x= 0.65, y= 1.20)])
        
        
        wc_top_scorers = wc_top_scorers.sort_values(by='goal_id', ascending=False)
        fig_top_scorers = go.Figure()
        # Add a bar trace for top scorers
        fig_top_scorers.add_trace(go.Bar(x=wc_top_scorers['player_name'],
                            y=wc_top_scorers['goal_id'],
                            marker=dict(color='pink'),
                            name='Top Scorers'))

        # Customize layout
        fig_top_scorers.update_layout(title='Top Scorers',
                        xaxis=dict(title='Player'),
                        yaxis=dict(title='Total Goals'),
                        height=600)


        # Define buttons
        buttons = [
            dict(label='Top 10',
                method='update',
                args=[{'x': [wc_top_scorers['player_name'].iloc[:10]],
                        'y': [wc_top_scorers['goal_id'].iloc[:10]]}]),
            dict(label='Top 20',
                method='update',
                args=[{'x': [wc_top_scorers['player_name'].iloc[:20]],
                        'y': [wc_top_scorers['goal_id'].iloc[:20]]}]),
            dict(label='Top 35',
                method='update',
                args=[{'x': [wc_top_scorers['player_name']],
                        'y': [wc_top_scorers['goal_id']]}])
        ]

        # Update layout with buttons
        fig_top_scorers.update_layout(updatemenus=[dict(buttons=buttons, x= 0.35, y= 1.25)])



    return fig_holder, fig_hosters, fig_timeline, fig_venues, fig_match_count, fig_goals_evo, fig_total_goals_per_min, fig_most_attended, fig_awards, fig_boxplot, fig_top_country_goals, fig_top_scorers
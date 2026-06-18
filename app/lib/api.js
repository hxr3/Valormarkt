const API_URL = "http://localhost:8000";


export async function getPlayer(name){

    const res = await fetch(
        `${API_URL}/player/${name}`
    );

    return await res.json();

}



export async function getTeam(name){

    const res = await fetch(
        `${API_URL}/team/${name}`
    );


    return await res.json();

}
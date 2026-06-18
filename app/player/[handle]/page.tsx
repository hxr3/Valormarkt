// app/player/[name]/page.tsx
"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";

import Card from "../../components/Card";


type Agent = {
  agent: string;
  usage: number;
  rating: number;
};


type Match = {
  match_id: string | number;
  event: string;

  stage?: string;
  phase?: string;

  result?: string;

  player_score?: number;
  opponent_score?: number;

  date?: string;

  player_team?: {
    name?: string;
  };

  opponent_team?: {
    name?: string;
  };
};


type Contract = {
  league?: string;
  role?: string;
  contract_end?: string;
  roster_status?: string;
  team_contact_information?: string;
};



type PastTeam = {
  id?: number;
  name?: string;
  role?: string;
  joined_date?: string;
  left_date?: string;
};



type PlayerData = {

  id?: number;

  handle?: string;

  real_name?: string;

  country?: string;


  tier?: string;


  team?: string;



  roles?: {

    roles?: string[];

    agents?: Agent[];

  };



  Value?: {

    tier?: string;

    performance?: number;

    market_value?: number;

  };



  contract?: Contract;



  socials?: {

    label?: string;

    url?: string;

  }[];



  last_matches?: Match[];



  past_teams?: PastTeam[];

};





export default function PlayerProfilePage() {


  const params = useParams();


  const name = params?.name as string;



  const [playerData, setPlayerData] =

    useState<PlayerData | null>(null);



  const [loading, setLoading] =

    useState(true);






  useEffect(() => {


    if (!name) return;



    async function fetchPlayer() {


      try {


        setLoading(true);



        const res = await fetch(

          `http://127.0.0.1:8000/player/${encodeURIComponent(name)}`

        );



        const data = await res.json();



        console.log("PLAYER:", data);



        if (!data.error) {

          setPlayerData(data);

        }



      } catch (err) {


        console.error(

          "Error loading player:",

          err

        );


      } finally {


        setLoading(false);


      }


    }



    fetchPlayer();



  }, [name]);








  if (loading) {


    return (

      <div className="p-8 text-white text-center">

        Loading Profile...

      </div>

    );


  }







  if (!playerData) {


    return (

      <div className="p-8 text-white text-center">

        Player not found.

      </div>

    );


  }







  const primaryRoles =

    playerData.roles?.roles?.join(", ") || "N/A";







  return (


    <div className="min-h-screen bg-zinc-950 text-white p-8">


      <div className="max-w-6xl mx-auto space-y-6">





        {/* HEADER */}



        <div className="bg-zinc-900 border border-zinc-800 rounded-xl p-6 flex flex-col md:flex-row justify-between">


          <div>


            <span className="bg-red-600 text-xs uppercase px-2 py-1 rounded font-bold">

              {playerData.tier?.replace("_", " ")}

            </span>



            <h1 className="text-5xl font-black mt-3">

              {playerData.handle}

            </h1>



            <p className="text-zinc-400 text-lg">

              {playerData.real_name}

              {" • "}

              {playerData.country}

            </p>




            <p className="text-zinc-500 mt-2">

              Current Team:

              <span className="text-white font-bold">

                {" "}

                {playerData.team || "Free Agent"}

              </span>

            </p>



          </div>






          <div className="text-right mt-5 md:mt-0">


            <p className="text-zinc-400">

              Market Value

            </p>



            <p className="text-4xl font-black text-green-400">

              $

              {playerData.Value?.market_value

                ? playerData.Value.market_value.toLocaleString()

                : "N/A"

              }

            </p>



          </div>



        </div>









        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">





          {/* MAIN */}



          <div className="md:col-span-2 space-y-6">





            <Card title="Agent Pool">


              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">



                {playerData.roles?.agents?.map(

                  (agent, index) => (


                    <div

                      key={index}

                      className="bg-zinc-950 border border-zinc-800 rounded-lg p-4 flex justify-between"

                    >


                      <div>


                        <p className="font-bold capitalize">

                          {agent.agent}

                        </p>



                        <p className="text-xs text-zinc-500">

                          Usage: {agent.usage} rounds

                        </p>



                      </div>





                      <div className="text-right">


                        <p className="text-xl font-bold text-red-500">

                          {agent.rating}

                        </p>


                        <p className="text-xs text-zinc-500">

                          Rating

                        </p>


                      </div>



                    </div>


                  )


                )}



              </div>


            </Card>







            <Card title="Recent Matches">


              <div className="space-y-3">


                {playerData.last_matches?.map(

                  (match) => (


                    <div

                      key={match.match_id}

                      className="bg-zinc-950 border border-zinc-800 rounded-lg p-4 flex justify-between"

                    >


                      <div>


                        <p className="font-bold">

                          {match.player_team?.name}

                          {" vs "}

                          {match.opponent_team?.name}

                        </p>



                        <p className="text-xs text-zinc-500">

                          {match.event}

                        </p>



                      </div>





                      <div className="text-right">


                        <p className="font-bold">

                          {match.player_score}

                          -

                          {match.opponent_score}

                        </p>



                        <p className="text-xs">

                          {match.result}

                        </p>


                      </div>



                    </div>


                  )


                )}



              </div>


            </Card>



          </div>








          {/* SIDE */}



          <div className="space-y-6">





            <Card title="Player Profile">


              <p>

                Roles:

                <span className="font-bold">

                  {" "}{primaryRoles}

                </span>

              </p>



              <p className="mt-2">


                Performance:

                {" "}

                {playerData.Value?.performance

                  ? (

                    playerData.Value.performance * 100

                  ).toFixed(1)

                  : "N/A"

                }%


              </p>



            </Card>








            <Card title="Contract">


              <p>

                League:

                {" "}

                {playerData.contract?.league}

              </p>



              <p>

                Status:

                {" "}

                {playerData.contract?.roster_status}

              </p>




              <p>

                Expires:

                {" "}

                {playerData.contract?.contract_end}

              </p>



            </Card>








            <Card title="Previous Teams">


              <div className="space-y-2">


                {playerData.past_teams?.map(

                  (team,index)=>(


                    <div

                      key={index}

                      className="text-sm text-zinc-300"

                    >

                      {team.name}

                    </div>


                  )


                )}



              </div>



            </Card>






          </div>





        </div>





      </div>


    </div>


  );

}
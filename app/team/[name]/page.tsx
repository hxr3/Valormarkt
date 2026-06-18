// app/team/[name]/page.tsx
"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";

import Card from "../../components/Card";


type Player = {
  handle?: string;
  real_name?: string;
  country?: string;
  role?: string;
};


type TeamData = {
  name?: string;

  country?: string;

  region?: string;

  tier?: string;

  logo?: string;

  ranking?: number;

  players?: Player[];

  value?: number;

  wins?: number;

  losses?: number;
};



export default function TeamPage() {


  const params = useParams();

  const name = params?.name as string;



  const [teamData, setTeamData] =
    useState<TeamData | null>(null);


  const [loading, setLoading] =
    useState(true);




  useEffect(() => {


    if (!name) return;



    async function fetchTeam() {


      try {


        setLoading(true);



        const res = await fetch(
          `http://127.0.0.1:8000/team/${name}`
        );



        const data = await res.json();



        if (!data.error) {

          setTeamData(data);

        }



      } catch (err) {


        console.error(
          "Error loading team:",
          err
        );


      } finally {


        setLoading(false);


      }

    }



    fetchTeam();


  }, [name]);





  if (loading) {

    return (

      <div className="p-8 text-white text-center">

        Loading Team...

      </div>

    );

  }




  if (!teamData) {

    return (

      <div className="p-8 text-white text-center">

        Team not found.

      </div>

    );

  }






  return (

    <div className="min-h-screen bg-zinc-950 text-white p-8">


      <div className="max-w-6xl mx-auto space-y-6">





        {/* TEAM HEADER */}


        <div className="bg-zinc-900 border border-zinc-800 rounded-xl p-6 flex flex-col md:flex-row justify-between">


          <div>


            <span className="bg-red-600 px-2 py-1 rounded text-xs uppercase font-bold">

              {teamData.tier || "Unknown Tier"}

            </span>



            <h1 className="text-5xl font-black mt-3">

              {teamData.name}

            </h1>




            <p className="text-zinc-400 text-lg">

              {teamData.region} • {teamData.country}

            </p>



          </div>




          <div className="text-right mt-5 md:mt-0">


            <p className="text-zinc-400">

              Team Market Value

            </p>


            <p className="text-4xl font-black text-green-400">


              $

              {teamData.value

                ? teamData.value.toLocaleString()

                : "N/A"

              }


            </p>



          </div>



        </div>






        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">





          {/* ROSTER */}



          <div className="md:col-span-2">


            <Card title="Current Roster">


              <div className="space-y-3">



                {teamData.players?.map(

                  (player: Player, index:number)=>(


                  <div

                    key={index}

                    className="bg-zinc-950 border border-zinc-800 rounded-lg p-4 flex justify-between"

                  >


                    <div>


                      <p className="font-bold text-lg">

                        {player.handle}

                      </p>



                      <p className="text-sm text-zinc-500">

                        {player.real_name}

                      </p>


                    </div>




                    <div className="text-right">


                      <p className="text-zinc-300">

                        {player.role || "Player"}

                      </p>



                      <p className="text-xs text-zinc-500">

                        {player.country}

                      </p>


                    </div>



                  </div>


                ))}



              </div>


            </Card>



          </div>







          {/* TEAM STATS */}



          <div className="space-y-6">



            <Card title="Team Statistics">


              <div className="space-y-3">



                <p>

                  Ranking:

                  <span className="font-bold">

                    {" "}

                    #{teamData.ranking || "N/A"}

                  </span>

                </p>




                <p>

                  Wins:

                  <span className="text-green-400 font-bold">

                    {" "}

                    {teamData.wins || 0}

                  </span>


                </p>




                <p>

                  Losses:

                  <span className="text-red-400 font-bold">

                    {" "}

                    {teamData.losses || 0}

                  </span>


                </p>



              </div>


            </Card>





            <Card title="Market Info">


              <p className="text-zinc-400 text-sm">

                Estimated roster value based on:

              </p>


              <ul className="text-sm mt-2 space-y-1">


                <li>✓ Player valuations</li>

                <li>✓ Tier level</li>

                <li>✓ Competitive results</li>


              </ul>


            </Card>



          </div>




        </div>



      </div>


    </div>


  );

}
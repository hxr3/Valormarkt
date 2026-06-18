"use client";

import { useState } from "react";
import Link from "next/link";


const API = "http://127.0.0.1:8000";



type PlayerResult = {

  id?: number;

  handle?: string;

  real_name?: string;

  team?: string;

  country?: string;

  tier?: string;

};





export default function PlayerSearch() {


  const [query, setQuery] = useState("");

  const [results, setResults] = useState<PlayerResult[]>([]);

  const [loading, setLoading] = useState(false);





  async function searchPlayers(value:string) {


    setQuery(value);



    if(value.length < 2){

      setResults([]);

      return;

    }



    try {


      setLoading(true);



      const res = await fetch(

        `${API}/players/search/${encodeURIComponent(value)}`

      );



      const data = await res.json();



      setResults(data);



    } catch(err){


      console.error(
        "Search error:",
        err
      );


    } finally {


      setLoading(false);


    }


  }







  return (

    <div className="relative">


      <input

        value={query}

        onChange={(e)=>searchPlayers(e.target.value)}

        placeholder="Search player..."

        className="
        w-full
        bg-zinc-950
        border
        border-zinc-800
        rounded-lg
        p-4
        text-white
        outline-none
        "

      />





      {loading && (

        <p className="text-sm text-zinc-500 mt-2">

          Searching...

        </p>

      )}







      {results.length > 0 && (


        <div className="
        absolute
        z-50
        mt-2
        w-full
        bg-zinc-900
        border
        border-zinc-800
        rounded-xl
        overflow-hidden
        ">



          {results.map((player)=> (



            <Link

              key={player.id}

              href={`/player/${encodeURIComponent(player.handle || "")}`}

            >



              <div

                className="
                p-4
                hover:bg-zinc-800
                cursor-pointer
                flex
                justify-between
                "

              >



                <div>


                  <p className="font-bold text-lg">

                    {player.handle}

                  </p>



                  <p className="text-sm text-zinc-400">

                    {player.real_name}

                  </p>



                </div>





                <div className="text-right">


                  <p className="text-sm text-zinc-300">

                    {player.team || "Free Agent"}

                  </p>



                  <p className="text-xs text-zinc-500">

                    {player.country}

                  </p>



                </div>



              </div>



            </Link>


          ))}



        </div>



      )}




    </div>


  );


}
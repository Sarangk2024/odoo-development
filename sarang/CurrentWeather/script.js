$(document).ready(()=>{

    // var city=""

    // $("#location").focusout(()=>{
    //     console.log("input filed called")
    //     city=get_city()
    //     console.log(city)
    // })

    // function get_city(){
    //     var city=$("#location").val().trim()
    //     return city
    // }

    var apiKey="8ebc0e2046c23f2fe45f74f7407a3c1e"

    $("#btn-submit").click(function(){

        var city=$("#location").val().trim()

        if (city==""){
            $("#locationError").html("Loaction Cannot be Empty");
            $("#locationError").css("color","red");
            $("#locationError").show();
        }
        
        $.ajax({
            url: "https://api.openweathermap.org/data/2.5/weather",
            type: 'GET',
            data:{
                q:city,
                appid:apiKey,
                unit:"metric"
            },
            success: function(data) {
                $("#locationError").hide();
                $(".weather-details").show()
                console.log(data);


                $("#city").text(data.name)


                $("#condition").text(data.weather[0].main)

                
                var iconcode=data.weather[0].icon

                var iconurl = "http://openweathermap.org/img/w/" + iconcode + ".png";
         

                $('#weather-icon').attr('src', iconurl);


                
                $("#latitude").text(data.coord.lat)
                $("#longitude").text(data.coord.lon)

                var kelvintemp=data.main.temp
                var digreetemp= kelvintemp-273.15
                digreetemp=Math.round(digreetemp)
                var fahrenheittemp=1.8*digreetemp+32
                fahrenheittemp=Math.round(fahrenheittemp)

                $("#ftemperature").text(fahrenheittemp)


                $("#dtemperature").text(digreetemp)


                $("#country").text(data.sys.country)


                $("#sunrise").text(data.sys.sunrise)
                $("#sunset").text(data.sys.sunset)


                
            },
            error: function (request, error) {
                $("#locationError").html("Enter a Valid Location");
                $("#locationError").css("color","red");
                $("#locationError").show();
            }
        });

    })

    //from latitude and longitude
    $("#btn-submitcordenate").click(()=>{
        getLocation()

        function getLocation() {
            if (navigator.geolocation) {
                navigator.geolocation.getCurrentPosition(success, error);
            } else {
                $("#locationError").html("Geolocation is not supported by this browser.");
                $("#locationError").css("color","red");
                $("#locationError").show();
            }
            }

            function success(position) {
                var latitude= position.coords.latitude
                var longitude= position.coords.longitude;


                $.ajax({
                url: "https://api.openweathermap.org/data/2.5/weather",
                type: 'GET',
                data:{
                    lat:latitude,
                    lon:longitude,
                    appid:apiKey,
                    unit:"metric"
                },
                success: function(data) {
                    $("#locationError").hide();
                    $(".weather-details").show()
                    console.log(data);

                   

                    $("#city").text(data.name)

                    

                    $("#condition").text(data.weather[0].main)

                    var iconcode=data.weather[0].icon

                    var iconurl = "http://openweathermap.org/img/w/" + iconcode + ".png";
         

                $('#weather-icon').attr('src', iconurl);

                    
                    $("#latitude").text(data.coord.lat)
                    $("#longitude").text(data.coord.lon)


                    $("#ftemperature").text(data.main.temp)


                    var dtemp =(data.main.temp-32)*0.555555556
                    dtemp=Math.floor(dtemp)

                    $("#dtemperature").text(dtemp)


                    $("#country").text(data.sys.country)


                    $("#sunrise").text(data.sys.sunrise)
                    $("#sunset").text(data.sys.sunset)


                    
                },
                error: function (request, error) {
                    $("#locationError").html("Enter a Valid Location");
                    $("#locationError").css("color","red");
                    $("#locationError").show();
                }
            });
            }

            function error() {
                alert("Sorry, no position available.");
            }
        })
})

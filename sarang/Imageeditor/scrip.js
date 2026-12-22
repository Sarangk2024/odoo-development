$('document').ready(()=>{


    var contrast=$("#constrast").val()
    var saturation=$("#saturation").val()
    var brightness=$("#brightness").val()
    var blur=$("#blur").val()
    var opacity=$("#opacity").val()
    var colour=$("#colour").val()
    var greyscale=$("#greyscale").val()
    var invert=$("#invert").val()

    


    $("#error").hide()
    $("#imagefield").hide()
    $("#imagecontrol").hide()
    

    $("#img-file").change(function(e){
        let file=e.target.files[0]      
        
        if(!file){
            return
        }

        if(!file.type.startsWith("image")){
            $("#error").show()
            $("#imagefield").hide()
        }
        else{
            $("#error").hide()
            $("#image-field").attr("src",file.name)
            $("#imagefield").show()
            $("#imagecontrol").show()
        }     
    })

    $(".fit-val").change(()=>{
        contrast=$("#constrast").val()
        saturation=$("#saturation").val()
        brightness=$("#brightness").val()
        blur=$("#blur").val()
        opacity=$("#opacity").val()
        colour=$("#colour").val()
        greyscale=$("#greyscale").val()
        invert=$("#invert").val()

        console.log("chnaged colour",colour);
        

        

        $("img").css('filter',
            'contrast('+contrast+'%)' + 'saturate('+saturation+'%)' + 'brightness('+brightness+'%)' + 'blur('+blur+'px)' + 'opacity('+opacity+'%)' + 'grayscale('+greyscale+'%)' + 'invert('+invert+'%)'
        )
        $("#image").css('background-color',colour)
        $("#image img").css('mix-blend-mode',"screen")

        

    })
    
    $("#reset").click(()=>{

        $("img").css('filter',
            'contrast('+100+'%)' + 'saturate('+100+'%)' + 'brightness('+100+'%)' + 'blur('+0+'px)' + 'opacity('+100+'%)' + 'grayscale('+0+'%)'+ 'invert('+0+'%)'
        )
        $('#constrast').val(100)
        $('#saturation').val(100)
        $('#brightness').val(100)
        $('#blur').val(0)
        $('#opacity').val(100)
        $('#colour').val("#000000")
        $('#greyscale').val(0)
        $('#invert').val(0)

        $("#image").css('background-color',colour)
        $("#image img").css('mix-blend-mode',normal)
        
    })

})           
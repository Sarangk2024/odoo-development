$(document).ready(()=>{


    $("#toggler1").addClass("fa-eye-slash")
    $("#toggler2").addClass("fa-eye-slash")

    $("#nameError").hide();
    $("#emailError").hide();
    $("#addressError").hide();
    $("#passwordError").hide();
    $("#confirmPasswordError").hide();
    $("#ageError").hide();
    $("#dobError").hide();


    var name_error=0;
    var email_error=0;
    var address_error=0;
    var password_error=0;
    var confirmpassword_error=0;
    var age_error=1;
    var dob_error=0;

    $("#name").keyup(()=>{
        check_name();
    });

    $("#email").keyup(()=>{
        check_emil();
    });

    $("#address").keyup(()=>{
        check_address();
    });

    $("#password").keyup(()=>{
        check_password();
    });

    $("#confirmPassword").keyup(()=>{
        check_confirmpassword();
    });

    $("#dob").focusout(()=>{
        check_Age();
    });

    $("#password,#confirmPassword").on("paste",function(e){
        e.preventDefault();
        openModal("Copy Pasting Not Allowed")
    })


    //show hide fucntion
    $("#toggler1").click(function(){
        var x = $("#password");

        if (x.prop('type') === "password") {
            x.prop('type',"text")
            $(this).removeClass("fa-eye-slash")
        } else {
            $(this).addClass("fa-eye-slash")
            x.prop('type',"password");
        }
    })
    

    //show hide fucntion
    $("#toggler2").click(function(){
        var x = $("#confirmPassword");

        if (x.prop('type') === "password") {
            x.prop('type',"text")
            $(this).removeClass("fa-eye-slash")
        } else {
            $(this).addClass("fa-eye-slash")
            x.prop('type',"password");
        }
    })
    


    function submitform(){
        check_name()
        check_emil()
        check_address()
        check_password()
        check_confirmpassword()
        check_Age()

    }


    //Name Check

    function check_name(){
        var pattern= /^[a-zA-Z]*$/;
        var name=$("#name").val();
        if (pattern.test(name) && name.length !== "" && name.length>3){
            $("#nameError").hide();
            name_error=0
        }
        else if(name.length == ""){
            $("#nameError").show();
            $("#nameError").html("Name Should not be empty");
            $("#nameError").css("color","red");
            name_error=1;
        }
        else if(!pattern.test(name)){
            $("#nameError").show();
            $("#nameError").html("Name Should be a Character");
            $("#nameError").css("color","red");
            name_error=1;
        }
        else if (name.length<=3) {
            $("#nameError").show();
            $("#nameError").html("Name Should be grater than 3");
            $("#nameError").css("color","red");
            name_error=1;
        }
        else{
            $("#nameError").show();
            $("#nameError").html("Please fill the Name Correctly");
            $("#nameError").css("color","red");
            name_error=1;
        }

    }

    //check address
    function check_address(){
        var address=$("#address").val();
        var len=address.length;
        if(len == ""){
            $("#addressError").show();
            $("#addressError").html("Address Should not be empty");
            $("#addressError").css("color","red");
            address_error=1;
        }
        else if (len<10) {
            $("#addressError").show();
            $("#addressError").html("Address Should be grater than 10");
            $("#addressError").css("color","red");
            address_error=1;
        }
        else if (len>10 && address!=""){
            $("#addressError").hide();
            address_error=0
        }

    }

    //Email Check

    function check_emil(){
        var pattern=/^([_\-0-9a-zA-Z]+)@([_\-\.0-9a-zA-Z]+)\.([a-zA-Z]){2,7}$/;
        var email=$("#email").val()

        if (pattern.test(email) && email.length !== ""){
            $("#emailError").hide();
            email_error=0
        }
        else{
            $("#emailError").html("Please fill the Email Correctly");
            $("#emailError").css("color","red");
            $("#emailError").show();
            email_error=1;
        }
    } 

    // Age  calculations

    function check_Age(){
        var dob = $('#dob').val();
        if(dob != ''){
            var today = new Date();
            var age = today.getFullYear() - new Date(dob).getFullYear();
            // if (dob==""){
            //     $("#ageError").html("Enter the dob");
            //     $("#ageError").css("color","red");
            //     $("#ageError").show();
            //     age_error=1;
            // }
            
            if(today.getFullYear() <= new Date(dob).getFullYear()
                && today.getMonth() <= new Date(dob).getMonth()
                && today.getDay() <= new Date(dob).getDay()){
                openModal("Dob Cannot be a future date")
                // $("#ageError").html("Dob Should not be greater than todays date");
                // $("#ageError").css("color","red");
                // $("#ageError").show();
                //$('#age').val("");
                age_error=1;
            }
            else if (age==0){
                openModal("Dob Should not be 0")
                // $("#ageError").html("Age Should be greater than 0");
                // $("#ageError").css("color","red");
                // $("#ageError").show();
                age_error=1;
            }
            else if(age<18){
                openModal("Dob Should not be less than 18 Years")
                // $("#ageError").html("Age Should be greater than 18");
                // $("#ageError").css("color","red");
                // $("#ageError").show();
                //$('#age').val("");
                age_error=1;
            }
            else{
                $('#age').val(age);
                age_error=0
            }
            
        }
    }

    //Passowrd Check

    // function check_password(){
    //     var pattern=/^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,15}$/;
    //     var password=$("#password").val()

    //     if (!pattern.test(password)){
    //         $("#passwordError").html("Make sure you password conatin one upper,lower case, digit,s pecial character");
    //         $("#passwordError").show();
    //         $("#passwordError").css("color","red");
    //         var password_error=true
    //     }
    //     else if (password.length<8){
    //         $("#passwordError").html("Minimum 8 Character requierd");
    //         $("#passwordError").show();
    //         $("#passwordError").css("color","red");
    //         var password_error=true
    //     }
    //     else{
    //         $("#passwordError").hide();
    //     }
        
    // }

    function check_password(){
        var pattern=/(?=.*\d)(?=.*[@$!%*?&])(?=.*[a-z])(?=.*[A-Z]).{8,}/
        //var pattern=/^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,15}$/;
        var upper_pattern=/[A-Z]+/
        var lower_pattern=/[a-z]+/
        var number_pattern=/[0-9]+/
        var special_pattern=/[@$!%*?&]/
        var password=$("#password").val()

        if (pattern.test(password)){
            $("#passwordError").hide();
            password_error=0
        }
        else if(password==""){
            $("#passwordError").html("Password Canno't be Empty");
            $("#passwordError").show();
            $("#passwordError").css("color","red");
            password_error=1
        }
        else if (password.length<8){
            $("#passwordError").html("Minimum 8 Character requierd");
            $("#passwordError").show();
            $("#passwordError").css("color","red");
            password_error=1
        } 
        else if (!upper_pattern.test(password)){
            $("#passwordError").html("Minimum 1 Upper Character requierd");
            $("#passwordError").show();
            $("#passwordError").css("color","red");
            password_error=1
        } 
        else if (!lower_pattern.test(password)){
            $("#passwordError").html("Minimum 1 Lower Character requierd");
            $("#passwordError").show();
            $("#passwordError").css("color","red");
            password_error=1
        } 
        else if (!number_pattern.test(password)){
            $("#passwordError").html("Minimum 1 number requierd");
            $("#passwordError").show();
            $("#passwordError").css("color","red");
            password_error=1
        } 
        else if (!special_pattern.test(password)){
            $("#passwordError").html("Minimum 1 Special requierd");
            $("#passwordError").show();
            $("#passwordError").css("color","red");
            password_error=1
        }
        else{
            $("#passwordError").html("Please fill the Password Correctly");
            $("#passwordError").show();
            $("#passwordError").css("color","red");
            password_error=1
        }
        
    }

    //Confirm Password Check

    function check_confirmpassword(){
        
        var password=$("#password").val();
        var confirmpassword=$("#confirmPassword").val();


        if (password==confirmpassword && !password=="" && !confirmpassword==""){
            $("#confirmPasswordError").hide();
            confirmpassword_error=0
        }
        else{
            if(password=="" && confirmpassword==""){
                $("#confirmPasswordError").show();
                $("#confirmPasswordError").html("Password Does not match");
                $("#confirmPasswordError").css("color","red");
                confirmpassword_error=1
            }
            else{
                $("#confirmPasswordError").show();
                $("#confirmPasswordError").html("Password Does not match");
                $("#confirmPasswordError").css("color","red");
                confirmpassword_error=1
            }
            
        }
    }

    $('#submit').click(function(e) {
    submitform()
    e.preventDefault()
    console.log(name_error,email_error,password_error,confirmpassword_error,age_error)
    
    if ((!name_error) && (!email_error) && (!password_error)&& (!confirmpassword_error)&& (!age_error)){
        window.location.href = 'https://www.cybrosys.com/' ;  
    } 
    
    // if (1){
    //     window.location.href = 'https://www.cybrosys.com/' ;  
    // } 
});
    
    
})

//password Show and Hide

//toggler1.classList.add('fa-eye-slash');
//toggler2.classList.add('fa-eye-slash');

// function passwordshow1() {
//   var x = document.getElementById("password");

//   if (x.type === "password") {
//     x.type = "text";
//     toggler1.classList.remove('fa-eye-slash');
//   } else {
//     toggler1.classList.add('fa-eye-slash');
//     x.type = "password";
//   }
// }

// function passwordshow2() {
//   var x = document.getElementById("confirmPassword");

//   if (x.type === "password") {
//     x.type = "text";
//     toggler2.classList.add('fa-eye-slash');
//   } else {
//     toggler2.classList.remove('fa-eye-slash');
//     x.type = "password";
//   }
// }



    

function openModal(message){

    $("#modalMessage").text(message)
    var modal=new bootstrap.Modal($("#myModal")[0])
    modal.show()
}

//button click


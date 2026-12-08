
var check = document.querySelector("#shippingInfo");

check.addEventListener("click", function() {

    if (check.checked == true) {

        // 주문 정보 이름을 배송 정보 이름에 복사
        document.querySelector("#shippingName").value
            = document.querySelector("#billingName").value;

        // 주문 정보 연락처를 배송 정보 연락처에 복사
        document.querySelector("#shippingTel").value
            = document.querySelector("#billingTel").value;

        // 주문 정보 주소를 배송 정보 주소에 복사
        document.querySelector("#shippingAddr").value
            = document.querySelector("#billingAddr").value;

    }
    else {

        // 체크 해제 시 배송 정보 비우기
        document.querySelector("#shippingName").value = "";

        document.querySelector("#shippingTel").value = "";

        document.querySelector("#shippingAddr").value = "";

    }

});

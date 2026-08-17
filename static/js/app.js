function saveProfile(){
  localStorage.setItem("mindcare_name", document.getElementById("profileName").value);
  localStorage.setItem("mindcare_college", document.getElementById("profileCollege").value);
  document.getElementById("profileStatus").textContent = "Profile saved in this browser.";
}

document.addEventListener("DOMContentLoaded", () => {
  const name = document.getElementById("profileName");
  const college = document.getElementById("profileCollege");
  if(name) name.value = localStorage.getItem("mindcare_name") || "";
  if(college) college.value = localStorage.getItem("mindcare_college") || "";
});

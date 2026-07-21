document.addEventListener('DOMContentLoaded', () => {
  const registrationModal = document.getElementById('registrationModal');

  if (!registrationModal) return;

  registrationModal.addEventListener('show.bs.modal', function (event) {
    const button = event.relatedTarget;
    const courseName = button?.getAttribute('data-course') || 'Course';
    const card = button?.closest('.feature-item');
    const priceText = card?.querySelector('.feature-number')?.textContent.trim() || '₦0';

    const dynamicTitle = registrationModal.querySelector('#dynamicCourseName');
    const courseInput = registrationModal.querySelector('#inputCourse');
    const priceInput = registrationModal.querySelector('#inputCoursePrice');
    const tuitionText = registrationModal.querySelector('#tuitionAmountText');

    if (dynamicTitle) dynamicTitle.textContent = courseName;
    if (courseInput) courseInput.value = courseName;
    if (priceInput) priceInput.value = priceText;
    if (tuitionText) tuitionText.textContent = priceText;
  });
});
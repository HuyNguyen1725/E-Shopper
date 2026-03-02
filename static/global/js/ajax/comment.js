$(document).on("click", ".btn.btn-primary.reply", function () {
  const comment_id = $(this).attr("id");
  $("#parent_id").val(comment_id);
  $("#binhLuan").attr(
    "placeholder",
    `Trả lời bình luận ${$(this).attr("name")}`,
  );
});

$(".btn.btn-primary.comment").click(function () {
  $("#parent_id").val("");
  $("#binhLuan").attr("placeholder", "Bình luận");
});

$("#comment").submit(function (e) {
  e.preventDefault();
  const form = $(this);
  $.ajax({
    url: form.attr("action"),
    data: form.serialize(),
    type: "POST",
    success: function (data) {
      if (data.success) {
        if (data.comments.parent_id === null) {
          $(".media-list").append(`<li class="media">
								<a class="pull-left" href="#">
									<img class="media-object" src="images/blog/man-two.jpg" alt="">
								</a>
								<div class="media-body">
									<ul class="sinlge-post-meta">
                                        <li><i class="fa fa-user"></i>${data.comments.author_name}</li>
										<li><i class="fa fa-clock-o"></i>${data.comments.created_at}</li>
										<li><i class="fa fa-calendar"></i></li>
									</ul>
									<p>${data.comments.comment}</p>
									<a href="#binhLuan" class="btn btn-primary reply" id="${data.comments.id}"><i class="fa fa-reply"></i>Replay</a>
								</div>
                                <ul id="reply-${data.comments.id}"></ul>
							</li>`);
        } else {
          $(`#reply-${data.comments.parent_id}`)
            .append(`<li class="media second-media">
										<a class="pull-left" href="#">
											<img class="media-object" src="images/blog/man-three.jpg" alt="">
										</a>
										<div class="media-body">
											<ul class="sinlge-post-meta">
												<li><i class="fa fa-user"></i>${data.comments.author_name}</li>
												<li><i class="fa fa-clock-o"></i>${data.comments.created_at}</li>
												<li><i class="fa fa-calendar"></i></li>
											</ul>
											<p>${data.comments.comment}</p>
											<a class="btn btn-primary reply" href="#binhLuan"><i id="${data.comments.id}" class="fa fa-reply"></i>Replay</a>
										</div>
									</li>`);
        }
      } else {
        alert(data.error);
      }
    },
  });
});

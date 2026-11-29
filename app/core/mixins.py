from django import forms

class FormStyleMixin:

    WIDGET_CLASSES = {
        forms.TextInput: "input w-full",
        forms.EmailInput: "input w-full",
        forms.PasswordInput: "input w-full",
        forms.NumberInput: "input w-full",
        forms.Select: "select w-full",
        forms.Textarea: "textarea w-full",
        forms.CheckboxInput: "checkbox w-full",
        forms.FileInput: "file-input w-full",
    }

    ERROR_CLASSES = {
        forms.Select: "select-error",
        forms.Textarea: "textarea-error",
        forms.CheckboxInput: "checkbox-error",
        forms.FileInput: "file-input-error",
    }
    DEFAULT_ERROR_CLASS = "input-error"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field_name, field in self.fields.items():
            widget = field.widget

            css_class = self.WIDGET_CLASSES.get(
                type(widget), "input"
            )

            existing = widget.attrs.get("class", "")
            classes = existing.split()

            if css_class not in classes:
                classes.append(css_class)

            if self.is_bound and self.errors.get(field_name):
                error_class = self.ERROR_CLASSES.get(
                    type(widget), self.DEFAULT_ERROR_CLASS
                )
                if error_class not in classes:
                    classes.append(error_class)

            widget.attrs["class"] = " ".join(classes)





# class FormStyleMixin:
#
#     WIDGET_CLASSES = {
#         forms.TextInput: "input w-full",
#         forms.EmailInput: "input w-full",
#         forms.PasswordInput: "input w-full",
#         forms.NumberInput: "input w-full",
#         forms.Select: "select w-full",
#         forms.Textarea: "textarea w-full",
#         forms.CheckboxInput: "checkbox w-full",
#         forms.FileInput: "file-input w-full",
#     }
#
#     def __init__(self, *args, **kwargs):
#         super().__init__(*args, **kwargs)
#
#         for field in self.fields.values():
#             widget = field.widget
#
#             css_class = self.WIDGET_CLASSES.get(
#                 type(widget), "input"
#             )
#
#             existing = widget.attrs.get("class", "")
#
#             classes = existing.split()
#
#             if css_class not in classes:
#                 classes.append(css_class)
#
#             widget.attrs["class"] = " ".join(classes)
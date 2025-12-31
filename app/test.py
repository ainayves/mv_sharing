from trakt import Trakt


Trakt.configuration.defaults.client(
    id="4a00c59100a3d364cb17e26b83fc9253e3a2cc95afd588471252bb40ee2e6370",
    secret="42bb1cab664e5acde11639b9c89456f86638914086789f398c09270e1af59adc",
)

# `watched` = {<key>: <Show>} dictionary
watched = Trakt["sync/watched"].movies()

print(watched)

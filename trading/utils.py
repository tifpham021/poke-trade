class TradeManager:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def validate_ownership(self, user, pokemon_ids):
        inventory = user.profile.pokemon or []
        owned_ids = {p['id'] for p in inventory}
        return all(pid in owned_ids for pid in pokemon_ids)

    def execute_trade(self, trade):
        sender = trade.sender
        receiver = trade.receiver
        offered_ids = [p['id'] for p in trade.offered_pokemon]
        requested_ids = [p['id'] for p in trade.requested_pokemon]

        if not self.validate_ownership(sender, offered_ids) or not self.validate_ownership(receiver, requested_ids):
            return False

        sender_inv = sender.profile.pokemon
        receiver_inv = receiver.profile.pokemon

        # remove requester's pokemon
        sender.profile.pokemon = [p for p in sender_inv if p['id'] not in offered_ids]

        # remove receiver's pokemon
        receiver.profile.pokemon = [p for p in receiver_inv if p['id'] not in requested_ids]

        # add the requester's pokemon
        sender.profile.pokemon += [p for p in receiver_inv if p['id'] in requested_ids]

        # add receiver's pokemon
        receiver.profile.pokemon += [p for p in sender_inv if p['id'] in offered_ids]
        sender.profile.save()
        receiver.profile.save()

        trade.status = 'accepted'
        trade.save()

        return True

from p1_random import P1Random

rng = P1Random()

# set variables
game_num = 0
player_hand = 0
player_win = 0
dealer_hand = 0
dealer_win = 0
ties = 0
menu = ''
card_value = 0
card_face = ''
hand = 0
player_win_percentage = 0
deal_card = True
game_escape = False

# Control the number of games the player will play
while deal_card:
    # print game number message
    game_num += 1
    print(f'START GAME #{game_num}\n')
    # 2 deal a card to the player automatically
    card_value = 0
    # deal a card to the player, set face and value for print
    card = rng.next_int(13) + 1
    if card == 1:
        card_face = 'ACE'
        card_value = 1
    elif 2 <= card <= 10:
        card_face = str(card)
        card_value = int(card)
    elif card == 11:
        card_face = 'JACK'
        card_value = 10
    elif card == 12:
        card_face = 'QUEEN'
        card_value = 10
    elif card == 13:
        card_face = 'KING'
        card_value = 10
    player_hand = card_value
    print(f'Your card is a {card_face}!')
    print(f'Your hand is: {player_hand}\n')

    # break in loop variable
    no_winner = True
    while no_winner:
        # menu options
        print('1. Get another card')
        print('2. Hold hand')
        print('3. Print statistics')
        print('4. Exit\n')
        # menu input
        menu = int(input('Choose an option: '))
        # menu selection logic and card results for deal another card
        if menu == 1:
            # deal a card to the player, set face and value for print
            card = rng.next_int(13) + 1
            if card == 1:
                card_face = 'ACE'
                card_value = 1
            elif 2 <= card <= 10:
                card_face = str(card)
                card_value = int(card)
            elif card == 11:
                card_face = 'JACK'
                card_value = 10
            elif card == 12:
                card_face = 'QUEEN'
                card_value = 10
            elif card == 13:
                card_face = 'KING'
                card_value = 10
            player_hand = card_value + player_hand
            print(f'Your card is a {card_face}!')
            print(f'Your hand is: {player_hand}\n')
            no_winner = True
            if player_hand == 21:
                print('BLACKJACK! You win!')
                no_winner = False
                player_win = player_win + 1
                player_hand = 0
            if player_hand > 22:
                print('You exceeded 21! You lose.\n')
                no_winner = False
                dealer_win = dealer_win + 1
                player_hand = 0

        # menu selection logic and deal dealer card
        elif menu == 2:
            if player_hand > 21:
                print(f'Your card is a {card_face}!')
                print(f'Your hand is: {player_hand}\n')
                print('You exceeded 21! You lose.\n')
                no_winner = False
                dealer_win = dealer_win + 1
                player_hand = 0
            dealer_hand = rng.next_int(11) + 16
            print(f"Dealer's hand: {dealer_hand}\n")
            print(f'Your hand is: {player_hand}\n ')
            # calculate who wins the round
            if player_hand > dealer_hand:
                if player_hand < 22:
                    print('You win!')
                    no_winner = False
                    deal_card = True
                    player_win = player_win + 1
                else:
                    print('You exceeded 21! You lose.')
                    no_winner = False
                    deal_card = True
                    dealer_win = dealer_win + 1
            elif player_hand < dealer_hand:
                if dealer_hand < 22:
                    print('Dealer wins!')
                    no_winner = False
                    deal_card = True
                    dealer_win = dealer_win + 1
                else:
                    print('You win!')
                    no_winner = False
                    deal_card = True
                    player_win = player_win + 1
            elif player_hand == dealer_hand:
                print("It's a tie! No one wins!")
                no_winner = False
                deal_card = True
                ties = ties + 1
            # iterative count for number of games and restart loop
            player_hand = 0
        # menu logic and statics calculations
        elif menu == 3:
            if player_hand > 21:
                print(f'Your card is a {card_face}!')
                print(f'Your hand is: {player_hand}\n')
                print('You exceeded 21! You lose.\n')
                no_winner = False
                dealer_win = dealer_win + 1
                player_hand = 0
            player_win_percentage = player_win / (game_num - 1)
            print(f'Number of Player wins: {player_win}')
            print(f'Number of Dealer wins: {dealer_win}')
            print(f'Number of tie games: {ties}')
            print(f'Total # of games played is: {game_num - 1 }')
            print(f'Percentage of Player wins: {player_win_percentage:.1%}\n')
            deal_card = False
        # menu logic for exiting
        elif menu == 4:
            no_winner = False
            deal_card = False
            exit()
        # error catching for invalid input
        else:
            print(f'Invalid input!')
            print(f'Please enter an integer value between 1 and 4.')

    deal_card = True
    no_winner = False
